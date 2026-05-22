import pytest
import json
import httpx
import respx
from nftforensics.pipeline import ForensicsPipeline

MOCK_RESPONSE = {
    "choices": [{"message": {"content": json.dumps({"signals": [{"signal_type": "circular_trading", "description": "Test", "confidence": 0.7}]})}}],
    "usage": {"prompt_tokens": 500, "completion_tokens": 100}
}

MOCK_REPORT = {
    "choices": [{"message": {"content": json.dumps({"summary": "Analysis complete.", "suspicion_level": "low"})}}],
    "usage": {"prompt_tokens": 300, "completion_tokens": 60}
}

@pytest.mark.asyncio
class TestPipeline:
    @respx.mock
    async def test_investigate_collection(self, db_path):
        respx.post("https://api.xiaomimimo.com/v1/chat/completions").mock(return_value=httpx.Response(200, json=MOCK_RESPONSE))
        pipeline = ForensicsPipeline(db_path=db_path)
        report = await pipeline.investigate_collection("BoredApeYachtClub")
        assert report.target == "BoredApeYachtClub"
        assert report.target_type == "collection"
        assert len(report.wash_trade_signals) >= 1

    @respx.mock
    async def test_investigate_wallet(self, db_path):
        respx.post("https://api.xiaomimimo.com/v1/chat/completions").mock(return_value=httpx.Response(200, json=MOCK_RESPONSE))
        pipeline = ForensicsPipeline(db_path=db_path)
        report = await pipeline.investigate_wallet("0x1234567890abcdef")
        assert report.target_type == "wallet"
