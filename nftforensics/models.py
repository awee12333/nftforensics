from __future__ import annotations
from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime
import uuid

SuspicionLevel = Literal["confirmed", "high", "medium", "low", "clean"]

class NFTTransaction(BaseModel):
    tx_hash: str
    collection: str
    token_id: str
    seller: str
    buyer: str
    price_eth: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class WashTradeSignal(BaseModel):
    id: str = Field(default_factory=lambda: uuid.uuid4().hex[:12])
    tx_hash: str
    collection: str
    signal_type: str  # circular_trading, self_trading, price_manipulation, shill_bidding
    description: str
    confidence: float = 0.0
    agent_source: str = ""

class ForensicsReport(BaseModel):
    run_id: str = Field(default_factory=lambda: uuid.uuid4().hex[:16])
    target: str  # collection or wallet address
    target_type: str = "collection"  # collection, wallet
    suspicion_level: SuspicionLevel = "clean"
    wash_trade_signals: list[WashTradeSignal] = []
    total_volume_eth: float = 0.0
    suspicious_volume_eth: float = 0.0
    wash_trade_percentage: float = 0.0
    summary: str = ""
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class TokenUsage(BaseModel):
    agent_name: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    model: str = ""
