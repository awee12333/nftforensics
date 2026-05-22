from nftforensics.agents.pattern_detector import PatternDetector
from nftforensics.agents.transaction_collector import TransactionCollector

class TestPatternDetector:
    def setup_method(self):
        self.detector = PatternDetector()
        self.collector = TransactionCollector()

    def test_detect_returns_signals(self):
        txs = self.collector.collect_transactions("TestCollection")
        signals = self.detector.detect(txs)
        assert isinstance(signals, list)

    def test_detect_self_trading(self):
        from nftforensics.models import NFTTransaction
        from datetime import datetime
        txs = [NFTTransaction(tx_hash="0xabc", collection="Test", token_id="1", seller="0xAAA", buyer="0xAAA", price_eth=1.0)]
        signals = self.detector._detect_self_trading(txs)
        assert len(signals) == 1
        assert signals[0].signal_type == "self_trading"

    def test_detect_circular(self):
        from nftforensics.models import NFTTransaction
        from datetime import datetime
        txs = [
            NFTTransaction(tx_hash="0x1", collection="Test", token_id="1", seller="0xA", buyer="0xB", price_eth=1.0),
            NFTTransaction(tx_hash="0x2", collection="Test", token_id="2", seller="0xB", buyer="0xA", price_eth=1.2),
        ]
        signals = self.detector._detect_circular(txs)
        assert len(signals) >= 1
        assert signals[0].signal_type == "circular_trading"

    def test_detect_price_manipulation(self):
        from nftforensics.models import NFTTransaction
        from datetime import datetime, timedelta
        txs = [
            NFTTransaction(tx_hash="0x1", collection="Test", token_id="99", seller="0xA", buyer="0xB", price_eth=1.0, timestamp=datetime.utcnow() - timedelta(hours=2)),
            NFTTransaction(tx_hash="0x2", collection="Test", token_id="99", seller="0xB", buyer="0xC", price_eth=5.0, timestamp=datetime.utcnow()),
        ]
        signals = self.detector._detect_price_manipulation(txs)
        assert len(signals) >= 1
        assert signals[0].signal_type == "price_manipulation"
