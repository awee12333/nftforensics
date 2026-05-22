import pytest
import json
import httpx
import respx
from nftforensics.agents.wash_trade_analyzer import WashTradeAnalyzer
from nftforensics.agents.provenance_tracer import ProvenanceTracer
from nftforensics.agents.report_generator import ReportGenerator
from nftforensics.token_tracker import TokenTracker
from nftforensics.models import NFTTransaction, WashTradeSignal

MOCK_WASH_RESPONSE = {
    "choices": [{"message": {"content": json.dumps({"signals": [
        {"signal_type": "circular_trading", "description": "Wallet cluster detected", "confidence": 0.8}
    ]})}}],
    "usage": {"prompt_tokens": 500, "completion_tokens": 120}
}

MOCK_PROV_RESPONSE = {
    "choices": [{"message": {"content": json.dumps({"signals": [
        {"signal_type": "wallet_cluster", "description": "3 wallets funded by same source", "confidence": 0.85}
    ]})}}],
    "usage": {"prompt_tokens": 600, "completion_tokens": 150}
}

MOCK_REPORT_RESPONSE = {
    "choices": [{"message": {"content": json.dumps({"summary": "Medium suspicion of wash trading detected.", "suspicion_level": "medium"})}}],
    "usage": {"prompt_tokens": 400, "completion_tokens": 80}
}

@pytest.fixture
def tracker(db_path):
    return TokenTracker("test_run", db_path)

@pytest.mark.asyncio
class TestWashTradeAnalyzer:
    @respx.mock
    async def test_analyze(self, tracker):
        respx.post("https://api.xiaomimimo.com/v1/chat/completions").mock(return_value=httpx.Response(200, json=MOCK_WASH_RESPONSE))
        agent = WashTradeAnalyzer(tracker=tracker)
        txs = [NFTTransaction(tx_hash="0x1", collection="Test", token_id="1", seller="0xA", buyer="0xB", price_eth=1.0)]
        signals = await agent.analyze("Test", txs, [])
        await agent.close()
        assert len(signals) == 1
        assert signals[0].signal_type == "circular_trading"

@pytest.mark.asyncio
class TestProvenanceTracer:
    @respx.mock
    async def test_analyze(self, tracker):
        respx.post("https://api.xiaomimimo.com/v1/chat/completions").mock(return_value=httpx.Response(200, json=MOCK_PROV_RESPONSE))
        agent = ProvenanceTracer(tracker=tracker)
        txs = [NFTTransaction(tx_hash="0x1", collection="Test", token_id="1", seller="0xA", buyer="0xB", price_eth=1.0)]
        signals = await agent.analyze("Test", txs)
        await agent.close()
        assert len(signals) == 1

@pytest.mark.asyncio
class TestReportGenerator:
    @respx.mock
    async def test_generate(self, tracker):
        respx.post("https://api.xiaomimimo.com/v1/chat/completions").mock(return_value=httpx.Response(200, json=MOCK_REPORT_RESPONSE))
        agent = ReportGenerator(tracker=tracker)
        signals = [WashTradeSignal(tx_hash="0x1", collection="Test", signal_type="circular_trading", description="test", confidence=0.8)]
        summary, level = await agent.generate_summary("Test", signals, 100.0)
        await agent.close()
        assert level == "medium"
        assert "wash" in summary.lower()
