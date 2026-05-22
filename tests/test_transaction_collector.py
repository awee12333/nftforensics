from nftforensics.agents.transaction_collector import TransactionCollector

class TestTransactionCollector:
    def setup_method(self):
        self.collector = TransactionCollector()

    def test_collect_transactions(self):
        txs = self.collector.collect_transactions("BoredApeYachtClub")
        assert len(txs) == 50
        assert all(tx.collection == "BoredApeYachtClub" for tx in txs)

    def test_collect_wallet_history(self):
        txs = self.collector.collect_wallet_history("0x1234567890abcdef")
        assert len(txs) == 30

    def test_sample_collections(self):
        assert len(self.collector.SAMPLE_COLLECTIONS) >= 8
