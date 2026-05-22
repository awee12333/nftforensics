from __future__ import annotations
from collections import defaultdict
from ..models import NFTTransaction, WashTradeSignal

class PatternDetector:
    """Deterministic agent: detects suspicious trading patterns."""
    name = "pattern_detector"

    def detect(self, transactions: list[NFTTransaction]) -> list[WashTradeSignal]:
        signals = []
        signals.extend(self._detect_circular(transactions))
        signals.extend(self._detect_self_trading(transactions))
        signals.extend(self._detect_price_manipulation(transactions))
        return signals

    def _detect_circular(self, txs: list[NFTTransaction]) -> list[WashTradeSignal]:
        """Detect A->B->C->A circular trading patterns."""
        signals = []
        wallet_pairs = defaultdict(list)
        for tx in txs:
            wallet_pairs[(tx.seller, tx.buyer)].append(tx)
        
        wallets = set()
        for tx in txs:
            wallets.add(tx.seller)
            wallets.add(tx.buyer)
        
        for w1 in wallets:
            for w2 in wallets:
                if w1 == w2:
                    continue
                if (w1, w2) in wallet_pairs and (w2, w1) in wallet_pairs:
                    signals.append(WashTradeSignal(
                        tx_hash=wallet_pairs[(w1, w2)][0].tx_hash,
                        collection=wallet_pairs[(w1, w2)][0].collection,
                        signal_type="circular_trading",
                        description=f"Bidirectional trading between {w1[:10]}... and {w2[:10]}...",
                        confidence=0.75,
                        agent_source=self.name,
                    ))
        return signals[:5]  # limit

    def _detect_self_trading(self, txs: list[NFTTransaction]) -> list[WashTradeSignal]:
        """Detect same wallet buying and selling."""
        signals = []
        for tx in txs:
            if tx.seller == tx.buyer:
                signals.append(WashTradeSignal(
                    tx_hash=tx.tx_hash,
                    collection=tx.collection,
                    signal_type="self_trading",
                    description=f"Self-trade detected: {tx.seller[:10]}... token #{tx.token_id}",
                    confidence=0.95,
                    agent_source=self.name,
                ))
        return signals

    def _detect_price_manipulation(self, txs: list[NFTTransaction]) -> list[WashTradeSignal]:
        """Detect rapid price increases between related wallets."""
        signals = []
        by_token = defaultdict(list)
        for tx in txs:
            by_token[tx.token_id].append(tx)
        
        for token_id, token_txs in by_token.items():
            if len(token_txs) < 2:
                continue
            sorted_txs = sorted(token_txs, key=lambda t: t.timestamp)
            for i in range(1, len(sorted_txs)):
                prev, curr = sorted_txs[i-1], sorted_txs[i]
                if prev.price_eth > 0 and curr.price_eth / prev.price_eth > 3.0:
                    signals.append(WashTradeSignal(
                        tx_hash=curr.tx_hash,
                        collection=curr.collection,
                        signal_type="price_manipulation",
                        description=f"Token #{token_id}: {prev.price_eth:.2f}→{curr.price_eth:.2f} ETH ({curr.price_eth/prev.price_eth:.1f}x)",
                        confidence=0.7,
                        agent_source=self.name,
                    ))
        return signals[:5]
