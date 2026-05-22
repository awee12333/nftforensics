# 🔍 NFTForensics

**Trust, but verify — every JPEG.**

AI-powered NFT forensics platform that detects wash trading, circular trading, and price manipulation across collections and wallets. Powered by MiMo API.

[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![Next.js](https://img.shields.io/badge/frontend-Next.js%2014-black)]()

---

## Architecture

```
Transactions → [1. TransactionCollector] → [2. PatternDetector] → [3. WashTradeAnalyzer] ─┐
                  (Deterministic)            (Deterministic)       [4. ProvenanceTracer]   ├→ [5. ReportGenerator]
                                                                    (LLM: parallel)       ─┘    (LLM: mimo-v2.5)
```

| Agent | Type | Model | Purpose |
|-------|------|-------|---------|
| Transaction Collector | Deterministic | — | Gather NFT trades from chain |
| Pattern Detector | Deterministic | — | Detect circular, self-trade, price manipulation |
| Wash Trade Analyzer | LLM | mimo-v2.5 | Deep analysis of trading patterns |
| Provenance Tracer | LLM | mimo-v2.5pro | Wallet clustering and funding source analysis |
| Report Generator | LLM | mimo-v2.5 | Synthesize findings into actionable report |

**Token target:** ~7M tokens/day

---

## Quick Start

```bash
git clone https://github.com/awee12333/nftforensics.git
cd nftforensics
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"

export MIMO_API_KEY="your-key"

# Investigate collection
nftforensics investigate BoredApeYachtClub

# Investigate wallet
nftforensics wallet 0x1234...

# API server
uvicorn nftforensics.api.app:app --port 8000
```

### Frontend
```bash
cd frontend && npm install && npm run dev
```

---

## API
```
GET /api/status
GET /api/collections
GET /api/reports
GET /api/reports/{target}
```

---

## License

Apache 2.0
