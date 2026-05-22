from __future__ import annotations
from ..models import NFTTransaction
from datetime import datetime, timedelta
import random

class TransactionCollector:
    """Deterministic agent: collects NFT transaction data from chain."""
    name = "transaction_collector"

    SAMPLE_COLLECTIONS = [
        "BoredApeYachtClub", "CryptoPunks", "Azuki", "Doodles",
        "CloneX", "Moonbirds", "Pudgy Penguins", "DeGods"
    ]

    def collect_transactions(self, collection: str, days: int = 7) -> list[NFTTransaction]:
        """Simulate collecting transactions for a collection."""
        txs = []
        wallets = [f"0x{random.randint(0, 2**160):040x}" for _ in range(20)]
        for i in range(50):
            seller = random.choice(wallets)
            buyer = random.choice(wallets)
            txs.append(NFTTransaction(
                tx_hash=f"0x{random.randint(0, 2**256):064x}",
                collection=collection,
                token_id=str(random.randint(1, 10000)),
                seller=seller,
                buyer=buyer,
                price_eth=round(random.uniform(0.5, 50.0), 3),
                timestamp=datetime.utcnow() - timedelta(hours=random.randint(1, days*24)),
            ))
        return txs

    def collect_wallet_history(self, wallet: str, days: int = 30) -> list[NFTTransaction]:
        """Simulate collecting all NFT transactions for a wallet."""
        txs = []
        collections = random.sample(self.SAMPLE_COLLECTIONS, 4)
        other_wallets = [f"0x{random.randint(0, 2**160):040x}" for _ in range(10)]
        for i in range(30):
            is_buy = random.random() > 0.5
            txs.append(NFTTransaction(
                tx_hash=f"0x{random.randint(0, 2**256):064x}",
                collection=random.choice(collections),
                token_id=str(random.randint(1, 10000)),
                seller=random.choice(other_wallets) if is_buy else wallet,
                buyer=wallet if is_buy else random.choice(other_wallets),
                price_eth=round(random.uniform(0.1, 30.0), 3),
                timestamp=datetime.utcnow() - timedelta(hours=random.randint(1, days*24)),
            ))
        return txs
