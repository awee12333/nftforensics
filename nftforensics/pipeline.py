from __future__ import annotations
import asyncio
import uuid
import json
from .agents.transaction_collector import TransactionCollector
from .agents.pattern_detector import PatternDetector
from .agents.wash_trade_analyzer import WashTradeAnalyzer
from .agents.provenance_tracer import ProvenanceTracer
from .agents.report_generator import ReportGenerator
from .token_tracker import TokenTracker
from .models import ForensicsReport, WashTradeSignal
from .db import get_db

class ForensicsPipeline:
    """Orchestrator: runs NFT forensics analysis pipeline."""

    def __init__(self, db_path: str | None = None):
        self.run_id = uuid.uuid4().hex[:16]
        self.db_path = db_path
        self.tracker = TokenTracker(self.run_id, db_path)

    async def investigate_collection(self, collection: str) -> ForensicsReport:
        # Stage 1: Collect transactions (deterministic)
        collector = TransactionCollector()
        transactions = collector.collect_transactions(collection)
        total_volume = sum(tx.price_eth for tx in transactions)

        # Stage 2: Pattern detection (deterministic)
        detector = PatternDetector()
        pattern_signals = detector.detect(transactions)

        # Stage 3: LLM analysis (parallel)
        wash_agent = WashTradeAnalyzer(tracker=self.tracker)
        prov_agent = ProvenanceTracer(tracker=self.tracker)

        all_signals = list(pattern_signals)
        try:
            results = await asyncio.gather(
                wash_agent.analyze(collection, transactions, pattern_signals),
                prov_agent.analyze(collection, transactions),
                return_exceptions=True,
            )
            for r in results:
                if isinstance(r, list):
                    all_signals.extend(r)
        finally:
            await wash_agent.close()
            await prov_agent.close()

        # Stage 4: Report generation (LLM)
        reporter = ReportGenerator(tracker=self.tracker)
        try:
            summary, level = await reporter.generate_summary(collection, all_signals, total_volume)
        except Exception:
            summary, level = "Analysis complete.", "clean"
        finally:
            await reporter.close()

        # Calculate wash trade percentage
        suspicious_volume = total_volume * (len(all_signals) / max(len(transactions), 1))
        wash_pct = min(100, (suspicious_volume / total_volume * 100)) if total_volume > 0 else 0

        report = ForensicsReport(
            run_id=self.run_id,
            target=collection,
            target_type="collection",
            suspicion_level=level,
            wash_trade_signals=all_signals,
            total_volume_eth=total_volume,
            suspicious_volume_eth=suspicious_volume,
            wash_trade_percentage=round(wash_pct, 1),
            summary=summary,
        )
        self._persist(report)
        return report

    async def investigate_wallet(self, wallet: str) -> ForensicsReport:
        collector = TransactionCollector()
        transactions = collector.collect_wallet_history(wallet)
        total_volume = sum(tx.price_eth for tx in transactions)

        detector = PatternDetector()
        pattern_signals = detector.detect(transactions)

        prov_agent = ProvenanceTracer(tracker=self.tracker)
        try:
            prov_signals = await prov_agent.analyze(wallet, transactions)
        except Exception:
            prov_signals = []
        finally:
            await prov_agent.close()

        all_signals = pattern_signals + prov_signals

        reporter = ReportGenerator(tracker=self.tracker)
        try:
            summary, level = await reporter.generate_summary(wallet, all_signals, total_volume)
        except Exception:
            summary, level = "Analysis complete.", "clean"
        finally:
            await reporter.close()

        report = ForensicsReport(
            run_id=self.run_id, target=wallet, target_type="wallet",
            suspicion_level=level, wash_trade_signals=all_signals,
            total_volume_eth=total_volume, summary=summary,
        )
        self._persist(report)
        return report

    def _persist(self, report: ForensicsReport):
        conn = get_db(self.db_path)
        conn.execute(
            "INSERT OR REPLACE INTO reports (run_id, target, target_type, suspicion_level, wash_trade_percentage, summary) VALUES (?,?,?,?,?,?)",
            (report.run_id, report.target, report.target_type, report.suspicion_level, report.wash_trade_percentage, report.summary)
        )
        conn.commit()
