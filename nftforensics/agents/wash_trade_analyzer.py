from __future__ import annotations
import json
from .base import BaseAgent
from ..models import WashTradeSignal, NFTTransaction
from ..config import MODEL_DEFAULT

class WashTradeAnalyzer(BaseAgent):
    name = "wash_trade_analyzer"
    model = MODEL_DEFAULT
    system_prompt = """You are an NFT wash trade forensics expert. Analyze transaction patterns and determine if wash trading is occurring.

Evaluate:
- Wallet clustering (related wallets trading with each other)
- Volume inflation patterns
- Timing anomalies (rapid back-and-forth)
- Price manipulation sequences
- Shill bidding indicators

Return JSON: {"signals": [{"signal_type": "circular_trading|self_trading|price_manipulation|shill_bidding", "description": "string", "confidence": 0.0-1.0}]}
"""

    async def analyze(self, collection: str, transactions: list[NFTTransaction], pattern_signals: list[WashTradeSignal]) -> list[WashTradeSignal]:
        tx_summary = f"Collection: {collection}, {len(transactions)} transactions\n"
        tx_summary += f"Existing signals: {len(pattern_signals)}\n"
        for s in pattern_signals[:5]:
            tx_summary += f"  - [{s.signal_type}] {s.description}\n"
        tx_summary += f"\nSample transactions:\n"
        for tx in transactions[:10]:
            tx_summary += f"  {tx.seller[:8]}→{tx.buyer[:8]} #{tx.token_id} {tx.price_eth}ETH\n"

        response, usage = await self.call_llm(tx_summary)
        try:
            data = json.loads(response)
            return [WashTradeSignal(tx_hash="llm_analysis", collection=collection, agent_source=self.name, **s) for s in data.get("signals", [])]
        except (json.JSONDecodeError, KeyError, TypeError):
            return []
