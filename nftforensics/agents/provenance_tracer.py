from __future__ import annotations
import json
from .base import BaseAgent
from ..models import WashTradeSignal, NFTTransaction
from ..config import MODEL_DEEP

class ProvenanceTracer(BaseAgent):
    name = "provenance_tracer"
    model = MODEL_DEEP
    system_prompt = """You are an NFT provenance and wallet forensics expert. Trace ownership history and identify suspicious wallet networks.

Analyze:
- Wallet funding sources (same funder = likely same entity)
- Transaction timing patterns (bot-like precision)
- Cross-collection activity (same wallets across multiple collections)
- New wallet creation patterns before trades
- Gas fee patterns indicating automation

Return JSON: {"signals": [{"signal_type": "circular_trading|self_trading|price_manipulation|shill_bidding|wallet_cluster", "description": "string", "confidence": 0.0-1.0}]}
"""

    async def analyze(self, target: str, transactions: list[NFTTransaction]) -> list[WashTradeSignal]:
        wallet_set = set()
        for tx in transactions:
            wallet_set.add(tx.seller)
            wallet_set.add(tx.buyer)
        
        prompt = f"Trace provenance for {target}. {len(transactions)} txs, {len(wallet_set)} unique wallets.\n"
        prompt += f"Wallet addresses: {list(wallet_set)[:10]}\n"
        prompt += "Analyze wallet relationships and identify clusters."

        response, usage = await self.call_llm(prompt)
        try:
            data = json.loads(response)
            return [WashTradeSignal(tx_hash="provenance", collection=target, agent_source=self.name, **s) for s in data.get("signals", [])]
        except (json.JSONDecodeError, KeyError, TypeError):
            return []
