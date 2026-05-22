# NFTForensics — Product Requirements Document

**MiMo 100T Grant Application** · Version 1.0 · 2026-05-22

---

## 1. Executive Summary

| Field | Value |
|---|---|
| **Project Name** | NFTForensics |
| **Tagline** | *Trust, but verify — every JPEG.* |
| **One-line Description** | An AI-powered forensic platform that detects NFT wash trading, verifies provenance, and flags stolen art across major marketplaces. |
| **Domain** | NFT Security / On-chain Forensics |
| **Target Token Consumption** | **4,000,000 tokens/day** (≈120M/month) |
| **Key Differentiator** | A four-agent forensic pipeline mixing deterministic on-chain checks with LLM-driven pattern reasoning — replacing the manual investigation work currently done by Chainalysis-style analysts at a fraction of the cost. |
| **Stack** | Python 3.10+, MiMo API, SQLite, Click+Rich CLI, FastAPI+SPA, pytest |

The NFT market lost an estimated $9B+ to wash trading in 2022-2024 and continues to hemorrhage value to fraud. Existing tools (Etherscan, OpenSea analytics) surface raw data but don't *interpret* it. NFTForensics closes that gap: paste a contract address, get a forensic report.

---

## 2. Problem Statement

### 2.1 The Problem

The NFT ecosystem has three structural integrity failures, all currently un-automated:

1. **Wash trading** — Traders cycle NFTs between wallets they control to inflate volume, fake "trending" status, and farm token incentives. A 2024 Chainalysis study found 24% of unique NFT sellers had engaged in wash trading; 110 wallets earned $8.9M in profits from it.
2. **Fake provenance** — Stolen art gets re-minted, floor-swept collections get re-listed as "rare," and artist impersonations dilute genuine creator value.
3. **Price manipulation** — Coordinated bid walls, sweep-and-list patterns, and royalty-evasion schemes distort price discovery, harming retail collectors who can't read the on-chain tea leaves.

### 2.2 Target Users

| Segment | Size | Pain Point | Willingness to Pay |
|---|---|---|---|
| **NFT Collectors** | ~5M active wallets | "Is this collection real or a pump-and-dump?" | $10-50/month for verified reports |
| **Marketplaces** | ~50 mid-tier (OpenSea, Blur, Magic Eden, Rarible, etc.) | Compliance pressure, brand damage from fraud | $5-50K/month for API access |
| **Artists** | ~500K active creators | Stolen-art monitoring | $5-20/month for monitoring |
| **Insurance / Lending** | ~20 NFT-collateralized lenders | Cannot price collateral confidently | $1-10K/month per integration |

### 2.3 Current Limitations

Existing options fail in distinct ways:

- **Etherscan / on-chain explorers** — raw data, no interpretation. A collector sees ten transfers but can't tell if it's organic trading or a wash loop.
- **Marketplace analytics (NFTGo, CryptoSlam)** — heuristic-based wash filters with high false-negative rates; no provenance verification beyond initial mint.
- **Manual analyst investigation** — accurate but $200-500/hour, not viable for retail collectors or real-time marketplace screening.
- **General LLM chatbots** — can reason about a transaction graph if you feed it the data, but lack the deterministic verification layer needed for trustworthy reports.

NFTForensics is the missing middle: deterministic on-chain truth + LLM-driven pattern recognition, packaged as both a CLI for power users and a hosted API for marketplaces.

---

## 3. Architecture Design

### 3.1 Multi-Agent Pipeline

```
┌────────────────────────────────────────────────────────────────────────┐
│                          NFTForensics Pipeline                         │
└────────────────────────────────────────────────────────────────────────┘

   [User Input: contract_address + token_id]
                       │
                       ▼
        ┌──────────────────────────────┐
        │  Orchestrator (asyncio)      │
        │  - Validates input           │
        │  - Pulls on-chain data       │
        │  - Manages retry/timeout     │
        └──────────────┬───────────────┘
                       │
        ┌──────────────┼───────────────┐
        │              │               │
        ▼              ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  Agent 1:    │ │  Agent 2:    │ │  Agent 3:    │
│  Provenance  │ │  Wash Trade  │ │  Price       │
│  Checker     │ │  Detector    │ │  Anomaly     │
│ (determ.)    │ │  (llm)       │ │  Analyzer    │
│              │ │              │ │  (llm)       │
│ Verifies     │ │ Detects      │ │ Flags        │
│ mint→current │ │ circular     │ │ suspicious   │
│ ownership    │ │ transfer     │ │ price jumps  │
│ chain        │ │ patterns     │ │ vs. floor    │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │
       └────────────────┼────────────────┘
                        ▼
            ┌────────────────────────┐
            │  Agent 4:              │
            │  Report Builder (llm)  │
            │                        │
            │  Aggregates findings   │
            │  into a forensic       │
            │  report w/ risk score  │
            └────────────┬───────────┘
                         │
                         ▼
              ┌────────────────────┐
              │  Output:           │
              │  - JSON report     │
              │  - Markdown PDF    │
              │  - Risk score 0-100│
              │  - SQLite log      │
              └────────────────────┘
```

### 3.2 Agent Roles & Boundaries

| Agent | Type | Determinism | Why this split? |
|---|---|---|---|
| Provenance Checker | Deterministic Python | 100% reproducible | Ownership chains are facts, not opinions — LLMs hallucinate addresses. |
| Wash Trade Detector | LLM (mimo-v2.5) | Probabilistic | Circular patterns require pattern recognition over noisy graphs; LLMs excel here. |
| Price Anomaly Analyzer | LLM (mimo-v2.5) | Probabilistic | "Suspicious" requires market context — comparable sales, trait rarity, timing. |
| Report Builder | LLM (mimo-100t) | Probabilistic, high-quality | Final synthesis needs the larger model for narrative coherence. |

### 3.3 Data Flow

1. **Ingestion** — User provides `(contract_address, token_id)` or `contract_address` for collection-level analysis.
2. **On-chain fetch** — Orchestrator pulls transfer history, sale history, and current ownership from Alchemy/Infura. Cached to SQLite for 24h.
3. **Parallel agent execution** — Provenance, Wash Trade, and Price Anomaly agents run concurrently (asyncio.gather).
4. **Synthesis** — Report Builder receives all three agent outputs as structured Pydantic models, produces final report.
5. **Persistence** — Report + token usage logged to SQLite. Report served via API or CLI.

### 3.4 Error Handling

- **Per-agent timeout**: 30s for deterministic, 90s for LLM agents.
- **Retry policy**: 3 attempts with exponential backoff (1s, 4s, 16s) for LLM calls; surface persistent failure to Report Builder as `agent_status: "degraded"`.
- **Partial reports**: If 1-2 agents fail, Report Builder generates a report with explicit gaps noted. Risk score reflects reduced confidence.
- **Graceful shutdown**: SIGTERM cancels in-flight agents, flushes SQLite, exits clean.
- **Rate limiting**: Token bucket (60 req/min default) to stay within MiMo API limits.

---

## 4. Agent Specifications

### 4.1 Provenance Checker (deterministic)

**Purpose**: Verify the unbroken chain of custody from mint to current owner; flag re-mints of stolen art.

**Inputs / Outputs (Pydantic)**:

```python
class ProvenanceInput(BaseModel):
    contract_address: str
    token_id: str
    chain: Literal["ethereum", "polygon", "solana"] = "ethereum"

class ProvenanceTransfer(BaseModel):
    from_address: str
    to_address: str
    block_number: int
    timestamp: datetime
    tx_hash: str

class ProvenanceOutput(BaseModel):
    minter: str
    current_owner: str
    transfer_count: int
    transfers: list[ProvenanceTransfer]
    is_known_stolen: bool             # cross-ref against stolen-art registry
    impersonation_risk: float         # 0-1, contract-name vs. known artists
    chain_intact: bool                # no anomalous gaps
    flags: list[str]
```

**Token consumption**: ~0 (no LLM calls; pure RPC + DB lookups).

**System prompt**: N/A — deterministic.

---

### 4.2 Wash Trade Detector (llm)

**Purpose**: Identify circular transfer patterns, related-wallet clusters, and incentive-farming behavior.

**Inputs / Outputs**:

```python
class WashTradeInput(BaseModel):
    contract_address: str
    token_id: str | None              # None = collection-level
    transfer_history: list[ProvenanceTransfer]
    wallet_clusters: list[list[str]]  # heuristic pre-clustering

class WashTradeFinding(BaseModel):
    pattern: Literal["circular", "round-trip", "cluster", "incentive-farming"]
    confidence: float
    wallets_involved: list[str]
    transactions: list[str]
    explanation: str

class WashTradeOutput(BaseModel):
    findings: list[WashTradeFinding]
    overall_wash_score: float         # 0-1
    summary: str
```

**Token consumption estimate**: ~3,500 tokens/run (2,500 prompt + 1,000 completion). The transfer graph is the bulk of the prompt.

**System prompt outline**:
> You are a forensic on-chain analyst specialized in NFT wash trading. Given a transfer history and pre-clustered wallets, identify circular flows, round-trip patterns, and incentive-farming. Return structured findings with confidence scores. Do NOT speculate beyond the data. If patterns are ambiguous, say so.

---

### 4.3 Price Anomaly Analyzer (llm)

**Purpose**: Detect bid manipulation, sweep-and-relist, and royalty evasion via price-pattern analysis.

**Inputs / Outputs**:

```python
class PriceAnomalyInput(BaseModel):
    contract_address: str
    token_id: str | None
    sale_history: list[Sale]
    floor_price_series: list[FloorPoint]
    rarity_rank: int | None

class PriceAnomaly(BaseModel):
    anomaly_type: Literal["pump", "dump", "wash-price", "royalty-evasion"]
    severity: float
    timestamp: datetime
    explanation: str

class PriceAnomalyOutput(BaseModel):
    anomalies: list[PriceAnomaly]
    overall_anomaly_score: float
    summary: str
```

**Token consumption estimate**: ~3,000 tokens/run (2,200 prompt + 800 completion).

**System prompt outline**:
> You are a market microstructure expert. Compare a token's sale history against the collection floor and rarity rank to identify pump/dump patterns, wash-price signals, and royalty evasion. Anchor every finding to specific timestamps and prices. Avoid generic statements.

---

### 4.4 Report Builder (llm, larger model)

**Purpose**: Synthesize all upstream findings into a single forensic report with a unified risk score and an actionable narrative.

**Inputs / Outputs**:

```python
class ReportInput(BaseModel):
    provenance: ProvenanceOutput
    wash_trade: WashTradeOutput | None
    price_anomaly: PriceAnomalyOutput | None
    agent_statuses: dict[str, Literal["ok", "degraded", "failed"]]

class ForensicReport(BaseModel):
    risk_score: int                   # 0-100
    risk_band: Literal["low", "medium", "high", "critical"]
    headline: str                     # one-sentence verdict
    sections: list[ReportSection]     # provenance, wash, price, recommendation
    citations: list[Citation]         # tx hashes, block numbers
    confidence: float
    generated_at: datetime
```

**Token consumption estimate**: ~6,000 tokens/run (4,000 prompt + 2,000 completion). Uses `mimo-100t` for narrative quality.

**System prompt outline**:
> You are a senior NFT forensic investigator producing a final report for a non-technical reader. Synthesize provenance, wash-trade, and price-anomaly findings into a clear narrative with a 0-100 risk score. Cite every claim with tx hashes or block numbers. Be calibrated — overstated risk loses user trust as fast as understated risk.

---

## 5. Token Consumption Plan

### 5.1 Per-Run Breakdown

| Agent | Prompt Tokens | Completion Tokens | Total per Run |
|---|---:|---:|---:|
| Provenance Checker | 0 | 0 | 0 |
| Wash Trade Detector | 2,500 | 1,000 | 3,500 |
| Price Anomaly Analyzer | 2,200 | 800 | 3,000 |
| Report Builder | 4,000 | 2,000 | 6,000 |
| **Total per Report** | **8,700** | **3,800** | **12,500** |

### 5.2 Daily Volume Targets

| Source | Reports/day | Tokens/day |
|---|---:|---:|
| Marketplace API integrations (3 partners @ ~50/day) | 150 | 1,875,000 |
| Collector self-serve dashboard (~80 active users @ ~10/day) | 800 | 1,000,000 |
| Artist monitoring batch jobs (~200 artists, daily sweep) | 200 | 2,500,000 |
| Internal research / quality eval | ~20 | 250,000 |
| **Total Daily** | **~1,170** | **~5,625,000** |

This exceeds the 4M/day target by ~40%, providing headroom for the initial usage ramp and the inevitable cases where reports re-run after data updates.

### 5.3 Projections

| Window | Reports | Tokens |
|---|---:|---:|
| Daily | 1,170 | 4-5.6M |
| Weekly | ~8,200 | ~28-39M |
| Monthly | ~35,000 | ~120-170M |
| Annualized | ~427,000 | ~1.5-2B |

### 5.4 Scaling Strategy

1. **Phase 1 (months 1-2)**: Launch CLI + web dashboard, target collector segment. ~500K tokens/day.
2. **Phase 2 (months 3-4)**: Land 1-2 marketplace partnerships with API integration. Bumps to ~2M/day.
3. **Phase 3 (months 5-6)**: Artist-monitoring batch product launches. Reaches 4M/day target.
4. **Phase 4 (months 7+)**: Expand to Solana + Polygon, add real-time streaming reports for pre-purchase checks. Aim 8-10M/day.

Cost discipline: aggressive prompt caching for repeated contract analysis (collection-level prompts share ~70% of context), per-tenant rate limits, and a smaller `mimo-v2.5` fallback for low-tier users.

---

## 6. Technical Stack

| Layer | Choice | Rationale |
|---|---|---|
| **Language** | Python 3.10+ | Mature async, Pydantic ecosystem, fits LLM tooling. |
| **LLM API** | MiMo (`mimo-v2.5`, `mimo-100t`) via OpenAI-compatible endpoint | Required by grant; OpenAI compatibility means clean swap with `openai.OpenAI(base_url=...)`. |
| **HTTP client** | `httpx` with custom retry middleware | Async-native, better timeouts than requests. |
| **Data validation** | Pydantic v2 | Type-safe contracts between agents; auto JSON schema for API. |
| **Storage** | SQLite (WAL mode) | Zero-ops for MVP; per-agent, per-day, per-run token tracking. Postgres path reserved for Phase 4. |
| **CLI** | Click + Rich | Click for command structure, Rich for the forensic-report rendering (tables, syntax highlighting on tx hashes). |
| **Web** | FastAPI + SPA (Preact) | FastAPI gives free OpenAPI docs for marketplace partners; Preact keeps the dashboard lean (~10KB). |
| **On-chain data** | Alchemy + fallback to Infura | NFT-specific endpoints; fallback for resilience. |
| **Tests** | pytest + pytest-asyncio + mocked transports | No network in CI; transport-level mocks of MiMo + Alchemy. |
| **Observability** | structlog → SQLite + optional Sentry | Local-first, opt-in remote. |
| **Packaging** | `uv` + `pyproject.toml` | Fast installs, reproducible lockfile. |

---

## 7. Implementation Roadmap

### Phase 1 — MVP (weeks 1-3)
- Provenance Checker (deterministic) end-to-end
- Wash Trade Detector with mocked LLM in tests
- SQLite token tracking
- CLI: `nftforensics analyze <contract> <token_id>`
- Single-collection demo report

### Phase 2 — Full Pipeline (weeks 4-6)
- Price Anomaly Analyzer
- Report Builder synthesis
- FastAPI service with `/v1/analyze` endpoint
- Preact dashboard with report viewer
- Auth (API keys), per-tenant rate limiting

### Phase 3 — Productionization (weeks 7-9)
- Stolen-art registry integration (cross-ref MissingNFT, OpenSea reports)
- Artist-impersonation detection
- Batch artist monitoring (cron + queue)
- PDF report export
- First marketplace partner pilot

### Phase 4 — Scale (weeks 10-12+)
- Multi-chain support (Solana, Polygon)
- Streaming pre-purchase checks (<5s latency)
- Postgres migration for high-throughput tenants
- Webhook subscriptions for ongoing monitoring
- Public benchmark dataset with labeled wash-trade cases

---

## 8. Success Metrics

### 8.1 Token Targets

- **Day 30**: 500K tokens/day sustained
- **Day 60**: 2M tokens/day sustained
- **Day 90**: 4M tokens/day (grant target)
- **Day 180**: 8M tokens/day with 2+ marketplace partners

### 8.2 Accuracy Benchmarks

Validated against a hand-labeled corpus of 1,000 NFT cases (500 wash-traded, 500 organic, drawn from 2023-2025 Chainalysis cases):

| Metric | Target | Stretch |
|---|---:|---:|
| Wash-trade detection precision | ≥ 0.90 | 0.95 |
| Wash-trade detection recall | ≥ 0.80 | 0.90 |
| Provenance chain accuracy | ≥ 0.99 | 1.00 |
| Price-anomaly precision | ≥ 0.75 | 0.85 |
| Report user-rated usefulness | ≥ 4.2/5 | 4.5/5 |

### 8.3 User Metrics

- 100 weekly active collectors by day 60
- 1 paid marketplace integration by day 90
- 500 weekly reports generated by day 90
- < 8s p95 analysis latency for single-token reports
- < 0.5% error rate on production traffic

---

## 9. Risk Mitigation

### 9.1 Technical Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| LLM hallucinates wallet addresses or tx hashes in report | High | High (trust killer) | Report Builder prompt forbids inventing identifiers; post-hoc validator regex-checks every cited address against the input data and rejects reports with unknown citations. |
| Wash-trade false positives damage user trust | Medium | High | Calibrated confidence scores, "needs human review" band for 0.5-0.7 confidence, explicit uncertainty in narrative. |
| Provenance data lags (RPC delays, chain reorgs) | Medium | Medium | Confirmation depth requirement (12 blocks Ethereum, 32 Solana); retry with backup RPC. |
| Token cost runs above projection | Medium | Medium | Prompt caching for collection-level repeated context; smaller-model tier; per-tenant quotas. |

### 9.2 API Dependencies

| Dependency | Failure Mode | Mitigation |
|---|---|---|
| MiMo API outage | Pipeline halts | Graceful degradation: deterministic provenance still returns; LLM agents marked `failed`; report explicitly notes degraded state. |
| Alchemy rate limit | Slow analyses | Infura fallback, request batching, 24h cache. |
| Stolen-art registry downtime | Provenance flag missing | Cached snapshot updated nightly; staleness flag in report. |

### 9.3 Scaling Challenges

- **SQLite write contention** at >50 req/s — migrate hot tables to Postgres in Phase 4. Schema is designed compatible from day one.
- **Long-context prompts** for large collections (10K+ tokens) — switch to `mimo-100t` automatically; chunked analysis with summary aggregation.
- **Marketplace SLAs** — pre-compute reports for top 1,000 collections nightly; serve cached for <100ms responses.

### 9.4 Adversarial Risk

Bad actors will probe the system to learn evasion patterns. Mitigations:
- Don't expose detection thresholds in API responses.
- Rotate prompt templates quarterly.
- Track adversarial patterns in a private feedback loop.

---

## 10. Grant Application Narrative

### Why this deserves MiMo tokens

NFTForensics is a **token-hungry workload by nature**: every analysis is a multi-stage reasoning task over noisy graph data, with a synthesis step that benefits from a large model. We project 4M tokens/day in steady state and 8-10M at scale — sustained, not bursty, because forensic analysis is a daily-recurring need for marketplaces and a per-purchase need for collectors.

The work showcases MiMo's strengths: long-context reasoning over transfer graphs, nuanced pattern recognition where simple rules fail, and high-quality narrative synthesis where output coherence matters. The deterministic-plus-LLM hybrid makes the LLM contribution legible — easy to evaluate, easy to celebrate.

### Ecosystem benefits

1. **NFT market integrity**: Every false-positive wash trade we surface returns capital to honest participants.
2. **Open benchmark dataset**: We commit to releasing our 1,000-case labeled corpus under a permissive license so the broader research community can compete on the same problem.
3. **Open-source CLI**: The `nftforensics` CLI ships under Apache 2.0; only the hosted API and report PDF export are commercial.
4. **MiMo case study**: A production-grade application of the OpenAI-compatible endpoint, useful as a reference for the next wave of MiMo-powered builders.

### Long-term vision

NFTForensics is the wedge into a larger product: **on-chain forensics-as-a-service**. NFTs today, fungible-token rug pulls and DeFi exploits tomorrow. The agent architecture generalizes — swap the Provenance Checker for a smart-contract bytecode analyzer, swap the Wash Trade Detector for a rug-pull pattern detector, and the same Report Builder produces the same kind of trusted, cited, narrative report.

In 12 months we expect to be the default forensic layer powering at least one major marketplace's "verified" badge, with a clear path to 50M+ tokens/day across the Web3 forensics surface area.

We're asking for grant support because the unit economics work *only* once we hit marketplace-partnership scale; the first three months of model usage are pre-revenue, and grant tokens turn that runway into a launchpad.

---

*Document version 1.0 · Prepared 2026-05-22 for MiMo 100T Grant submission.*


---

## Frontend (React Web Application)

### Tech Stack
| Layer | Technology |
|-------|-----------|
| Framework | Next.js 14 (App Router) |
| Language | TypeScript |
| Styling | Tailwind CSS + shadcn/ui |
| State | Zustand |
| Data Fetching | TanStack Query (React Query) |
| Charts | Recharts + D3.js |
| WebSocket | native WebSocket for real-time feeds |
| Build | Vite (for dev), Next.js (production) |

### Pages
| # | Page |
|---|------|
| 1 | Investigation Dashboard |
| 2 | Collection Analysis |
| 3 | Wallet Forensics |
| 4 | Wash Trade Detection |
| 5 | Report Viewer |

### Key Components
- `<NFTGrid />`
- `<WalletGraph />`
- `<WashTradeTimeline />`
- `<ProvenanceTree />`
- `<ForensicsReport />`

### API Integration
The React frontend connects to the FastAPI backend:
- REST endpoints for CRUD operations and historical data
- WebSocket for real-time streaming (alerts, live metrics)
- Authentication via JWT tokens

### Design System
- Dark theme (primary: slate-900, accent: brand color per project)
- Responsive: mobile-first, works on tablet and desktop
- Accessible: WCAG 2.1 AA compliant
- Animations: Framer Motion for transitions

