from __future__ import annotations
import json
from .base import BaseAgent
from ..models import ForensicsReport, WashTradeSignal
from ..config import MODEL_DEFAULT

class ReportGenerator(BaseAgent):
    name = "report_generator"
    model = MODEL_DEFAULT
    system_prompt = """You are an NFT forensics report writer. Synthesize findings into a clear, actionable report.

Given wash trade signals and analysis, produce a summary that includes:
- Overall suspicion level assessment
- Key findings
- Recommended actions

Return JSON: {"summary": "string", "suspicion_level": "confirmed|high|medium|low|clean"}
"""

    async def generate_summary(self, target: str, signals: list[WashTradeSignal], total_volume: float) -> tuple[str, str]:
        signals_text = "\n".join([f"- [{s.signal_type}] (conf: {s.confidence:.0%}) {s.description}" for s in signals[:15]])
        prompt = f"Target: {target}\nTotal volume: {total_volume:.1f} ETH\nSignals ({len(signals)}):\n{signals_text}"
        response, usage = await self.call_llm(prompt)
        try:
            data = json.loads(response)
            return data.get("summary", ""), data.get("suspicion_level", "clean")
        except (json.JSONDecodeError, KeyError):
            return "Analysis complete.", "clean"
