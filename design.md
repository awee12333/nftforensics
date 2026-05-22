# NFTForensics — UI/UX Design Document

**Version:** 1.0  
**Date:** 2026-05-22  
**Framework:** Next.js 14 + Tailwind CSS + shadcn/ui + Recharts  
**Domain:** NFT fraud detection and provenance analysis

---

## 1. Design Identity

### 1.1 Brand

- **Name:** NFTForensics
- **Icon:** Magnifying glass over NFT artwork frame
- **Tagline:** *Uncovering fraud in the digital art marketplace*

### 1.2 Color Palette

```css
:root {
  /* Primary — Dark Purple */
  --primary: #6D28D9;           /* Violet — NFT/digital art */
  --primary-hover: #7C3AED;
  --primary-muted: #5B21B6;
  --primary-light: #EDE9FE;

  /* Accent — Neon Pink */
  --accent: #EC4899;            /* Pink — art, creativity */
  --accent-hover: #F472B6;
  --accent-muted: #DB2777;

  /* Semantic — Fraud Indicators */
  --clean: #059669;             /* Green — no fraud detected */
  --clean-bg: #D1FAE5;
  --suspicious: #D97706;        /* Amber — suspicious activity */
  --suspicious-bg: #FEF3C7;
  --fraud: #DC2626;             /* Red — confirmed fraud */
  --fraud-bg: #FEE2E2;
  --investigating: #7C3AED;     /* Purple — under investigation */
  --investigating-bg: #EDE9FE;

  /* Background */
  --bg-primary: #0F0F1A;        /* Darker purple-tinted bg */
  --bg-secondary: #1A1A2E;
  --bg-tertiary: #25253D;
  --text-primary: #F8FAFC;
  --text-secondary: #A78BFA;
  --text-muted: #6B7280;
}
```

---

## 2. Layout Architecture

```
┌──────────────────────────────────────────────────────────────┐
│  🔍 NFTForensics          Collections: 156  ⚠️ 12 flagged  │
├────────────┬─────────────────────────────────────────────────┤
│            │                                                 │
│ 📊 Overview│  Page Content Area                              │
│            │                                                 │
│ 🖼️ Collections│                                              │
│            │                                                 │
│ 🔬 Investi-│                                                 │
│   gations  │                                                 │
│            │                                                 │
│ 🔄 Wash    │                                                 │
│   Trade    │                                                 │
│            │                                                 │
│ 📜 Provenan│                                                 │
│   ce       │                                                 │
│            │                                                 │
│ 📋 Reports │                                                 │
│            │                                                 │
│ ⚙️ Settings│                                                 │
├────────────┴─────────────────────────────────────────────────┤
│  Scanned: 1.2M NFTs · Flagged: 2,847 · Wash trades: $12M   │
└──────────────────────────────────────────────────────────────┘
```

---

## 3. Page Designs

### 3.1 Dashboard Overview (`/`)

```
┌──────────────────────────────────────────────────────────────┐
│  📊 NFT Fraud Dashboard                      Last 7 days ▼ │
├────────┬────────┬────────┬────────┬──────────────────────────┤
│NFTs    │Flagged │ Wash   │ Volume │                          │
│Scanned │  NFTs  │ Trades │Analyzed│  Fraud Type Distribution │
│ 1.2M   │ 2,847  │  892   │ $45M   │  ┌─────────────────┐    │
│ ↑ 15%  │ ↑ 8%   │ ↓ 12%  │ ↑ 22%  │  │ 🔄 Wash:   45%  │    │
│        │        │        │        │  │ 🎨 Copy:   25%  │    │
│        │        │        │        │  │ 📛 Scam:   18%  │    │
│        │        │        │        │  │ 🔗 Rug:    12%  │    │
├────────┴────────┴────────┴────────┤  └─────────────────┘    │
│                                    │                          │
│  Flagged Volume (7 days)           │  Top Flagged Collections│
│  ████                              │  ┌─────────────────┐    │
│  ██████        ████                │  │ 1. BAYC    124  │    │
│  ████████  ████████  ██████        │  │ 2. Azuki    89  │    │
│  ──────────────────────────        │  │ 3. Pudgy    67  │    │
│  Mon Tue Wed Thu Fri Sat Sun       │  │ 4. Doodles  45  │    │
│                                    │  │ 5. CloneX   38  │    │
├────────────────────────────────────┤  └─────────────────┘    │
│  Recent Alerts                     │                          │
│  ┌─────────────────────────────┐   │  Agent Pipeline          │
│  │ 🔄 Wash Trade Detected      │   │  ┌─────────────────┐    │
│  │ BAYC #1234: 5 circular txs  │   │  │ Mint Scan: ✅   │    │
│  │ Volume: $240K fake          │   │  │ Wash Det: ✅    │    │
│  ├─────────────────────────────┤   │  │ Provenance: ✅  │    │
│  │ 🎨 Copy-Mint Detected       │   │  │ Reporter: ✅    │    │
│  │ "CryptoPunk #9999" = copy   │   │  └─────────────────┘    │
│  │ of Punk #1234               │   │                          │
│  └─────────────────────────────┘   │                          │
└────────────────────────────────────┴──────────────────────────┘
```

---

### 3.2 Collections (`/collections`)

```
┌──────────────────────────────────────────────────────────────┐
│  🖼️ NFT Collections               [Add Collection to Watch]│
├──────────────────────────────────────────────────────────────┤
│  🔍 Search...    [Chain ▼] [Risk ▼] [Sort ▼]               │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ 🖼️ Bored Ape Yacht Club (BAYC)                       │   │
│  │ Chain: Ethereum · Floor: 12.5 ETH · Volume: $2.1M/24h│   │
│  │ Risk Score: 🟡 MEDIUM (62/100)                        │   │
│  │                                                       │   │
│  │ Flagged NFTs: 124 · Wash trades: 45 · Copies: 12     │   │
│  │ Suspicious volume: 8.2% of total                      │   │
│  │                                                       │   │
│  │ Recent Flags:                                         │   │
│  │ • BAYC #1234: 🔄 Wash trade (5 circular transfers)   │   │
│  │ • BAYC #5678: 🎨 Copy-mint of original #0234         │   │
│  │ • BAYC #9012: 📛 Listed on suspicious marketplace     │   │
│  │                                                       │   │
│  │ [View All] [Investigate] [Export Report]              │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ 🖼️ Azuki                                             │   │
│  │ Chain: Ethereum · Floor: 5.2 ETH · Volume: $890K/24h │   │
│  │ Risk Score: 🔴 HIGH (78/100)                          │   │
│  │                                                       │   │
│  │ Flagged NFTs: 89 · Wash trades: 67 · Copies: 5       │   │
│  │ Suspicious volume: 15.4% of total ⚠️                  │   │
│  │                                                       │   │
│  │ ⚠️ Alert: Unusual wash trading spike detected in      │   │
│  │    last 24 hours. 23 new circular transfer patterns.  │   │
│  │                                                       │   │
│  │ [View All] [Investigate] [Export Report]              │   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
```

**Components:**
- `CollectionCard` — Floor price, volume, risk score, flagged counts
- `RiskBadge` — Color-coded risk level with numeric score
- `FlagSummary` — Mini badges for wash/copy/scam/rug counts
- `RecentFlagList` — Last 3 flagged NFTs with fraud type icon

---

### 3.3 Investigation Detail (`/investigations/:id`)

```
┌──────────────────────────────────────────────────────────────┐
│  🔬 Investigation: BAYC #1234                                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  NFT Details                              │
│  │  ┌────────┐  │  Token ID: #1234                          │
│  │  │ 🖼️     │  │  Collection: Bored Ape Yacht Club        │
│  │  │  BAYC  │  │  Chain: Ethereum                          │
│  │  │ #1234  │  │  Current Owner: 0x8f3a...2d4b            │
│  │  └────────┘  │  Last Sale: 12.5 ETH ($24,000)           │
│  │              │  Created: 2022-03-15                      │
│  └──────────────┘                                           │
│                                                              │
│  Agent Pipeline Results                                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ 🔄 Wash Trade Analysis: CONFIRMED                     │   │
│  │                                                       │   │
│  │ Circular transfer pattern detected:                   │   │
│  │ 0xA → 0xB → 0xC → 0xD → 0xA                         │   │
│  │ All 5 wallets funded from same source: 0x9f3c...      │   │
│  │ Total fake volume: $240,000                           │   │
│  │ Time span: 48 hours                                   │   │
│  │                                                       │   │
│  │ Confidence: 97%                                       │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Ownership Timeline                                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ 2022-03  Mint → 0xA (original)                       │   │
│  │ 2022-06  Sale → 0xB (12 ETH)                         │   │
│  │ 2023-01  Transfer → 0xC (free) ⚠️                     │   │
│  │ 2023-01  Transfer → 0xD (free) ⚠️                     │   │
│  │ 2023-01  Transfer → 0xE (free) ⚠️                     │   │
│  │ 2023-01  Transfer → 0xA (free) ⚠️  ← Circular!       │   │
│  │ 2023-02  Listed → 25 ETH (wash inflated)              │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  [Generate Report] [Flag for Takedown] [Mark Clean]          │
└──────────────────────────────────────────────────────────────┘
```

**Components:**
- `NFTPreview` — Image thumbnail with metadata
- `PipelineResults` — 4-agent findings with confidence
- `OwnershipTimeline` — Vertical timeline of transfers
- `CircularFlowDiagram` — SVG visualization of circular transfers
- `WalletCluster` — Connected wallet visualization

---

### 3.4 Wash Trade Monitor (`/wash-trade`)

```
┌──────────────────────────────────────────────────────────────┐
│  🔄 Wash Trade Monitor                   Real-time · 1m poll│
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Wash Trade Volume (24h)                                     │
│  ┌──────────────────────────────────────────────┐           │
│  │  $800K│    ████                               │           │
│  │  $600K│████████████                           │           │
│  │  $400K│████████████████████                   │           │
│  │  $200K│████████████████████████████           │           │
│  │       └────────────────────────────           │           │
│  │        00:00  06:00  12:00  18:00             │           │
│  └──────────────────────────────────────────────┘           │
│                                                              │
│  Top Wash Trade Collections (24h)                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Collection      │ Wash Vol  │ % of Total │ Patterns  │   │
│  ├─────────────────┼───────────┼────────────┼───────────┤   │
│  │ Azuki           │ $340K     │ 15.4%      │ Circular  │   │
│  │ BAYC            │ $240K     │ 8.2%       │ Circular  │   │
│  │ Pudgy Penguins  │ $180K     │ 12.1%      │ Self-deal │   │
│  │ Doodles         │ $95K      │ 6.8%       │ Circular  │   │
│  │ CloneX          │ $67K      │ 4.5%       │ Ping-pong │   │
│  └─────────────────┴───────────┴────────────┴───────────┘   │
│                                                              │
│  Active Patterns Detected                                    │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ 🔄 Circular: A→B→C→D→A (4 active rings)              │   │
│  │ 🏓 Ping-pong: A↔B rapid alternating (7 pairs)        │   │
│  │ 🤝 Self-deal: Same wallet both sides (3 instances)   │   │
│  │ 📈 Artificial floor: Coordinated bids (2 collections)│   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
```

---

### 3.5 Provenance Tracker (`/provenance`)

```
┌──────────────────────────────────────────────────────────────┐
│  📜 Provenance Tracker                                       │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Search NFT: [Enter token ID or contract address...]        │
│                                                              │
│  Provenance Chain — CryptoPunk #1234                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                                                      │   │
│  │  ┌─────┐    ┌─────┐    ┌─────┐    ┌─────┐          │   │
│  │  │Mint │───▶│Sale │───▶│Sale │───▶│Current         │   │
│  │  │0xA  │    │0xB  │    │0xC  │    │0xD  │          │   │
│  │  │2020 │    │2021 │    │2022 │    │2023 │          │   │
│  │  │Free │    │4.2K │    │8.5K │    │12K  │          │   │
│  │  └─────┘    └─────┘    └─────┘    └─────┘          │   │
│  │      │          │          │          │              │   │
│  │   Original  Legitimate  Legitimate  ✅ Clean        │   │
│  │                                                      │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Authenticity Checks:                                        │
│  ✅ Original mint transaction verified                       │
│  ✅ No copy-mint detected                                    │
│  ✅ No circular transfers in history                         │
│  ✅ All sales through legitimate marketplaces                │
│  ✅ No sanctions-listed wallets in chain                     │
│                                                              │
│  Verdict: ✅ CLEAN — Authentic provenance, no fraud signals  │
└──────────────────────────────────────────────────────────────┘
```

---

### 3.6 Settings (`/settings`)

```
┌──────────────────────────────────────────────────────────────┐
│  ⚙️ Settings                                                 │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Detection Thresholds                                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Circular Transfer Min Steps  [====●======]  3        │   │
│  │ Wash Trade Confidence        [=======●===]  80%      │   │
│  │ Copy Similarity Threshold    [======●====]  85%      │   │
│  │ Suspicious Volume %          [====●======]  10%      │   │
│  │ Self-deal Time Window        [===●=======]  24h      │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  Watched Collections                                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ ✅ Bored Ape Yacht Club (Ethereum)                    │   │
│  │ ✅ Azuki (Ethereum)                                   │   │
│  │ ✅ Pudgy Penguins (Ethereum)                          │   │
│  │ ✅ Doodles (Ethereum)                                 │   │
│  │ ✅ CloneX (Ethereum)                                  │   │
│  │ [+ Add Collection]                                    │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  MiMo API Configuration                                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ API Key:  ••••••••••••mimo                             │   │
│  │ Model:    mimo-v2.5 (scanner)  mimo-100t (forensics) │   │
│  │ Budget:   2,500,000 tokens/day                        │   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
```

---

## 4. Component Library

| Component | Description | Used In |
|-----------|-------------|---------|
| `CollectionCard` | Floor, volume, risk, flag counts | Collections |
| `NFTPreview` | Image thumbnail + metadata | Investigation |
| `RiskBadge` | Fraud risk level badge | All pages |
| `FraudTypeIcon` | 🔄 wash, 🎨 copy, 📛 scam, 🔗 rug | All pages |
| `OwnershipTimeline` | Vertical transfer timeline | Investigation |
| `CircularFlowDiagram` | SVG circular transfer viz | Investigation, Wash Trade |
| `WashTradeChart` | Volume bar chart | Wash Trade |
| `ProvenanceChain` | Horizontal ownership chain | Provenance |
| `AuthChecklist` | Authenticity verification list | Provenance |
| `FlagSummary` | Mini fraud type counts | Collections, Dashboard |

---

## 5. Data Visualization

| Chart | Library | Use Case |
|-------|---------|----------|
| Wash Volume Bar | Recharts | Daily wash trade volume |
| Fraud Type Donut | Recharts (Pie) | Distribution of fraud types |
| Collection Risk Bar | Recharts (Bar) | Risk score by collection |
| Circular Flow | Custom SVG | Circular transfer patterns |
| Ownership Timeline | Custom SVG | NFT ownership chain |
| Floor Price Line | Recharts (Line) | Floor price with wash overlay |

---

## 6-9. Standard Sections

**Responsive:** Mobile (single column), Tablet (2-col), Desktop (full dashboard)  
**Accessibility:** WCAG AA, fraud types use icons + text, keyboard nav  
**Animations:** Timeline slide-in (300ms), fraud badge pop (200ms), flow diagram draw (500ms)  
**Stack:** Next.js 14, Tailwind, shadcn/ui, Recharts, Zustand, TanStack Query, OpenSea API

---

*Design document generated for NFTForensics — MiMo 100T Grant Application*


---

## Frontend Design (React/Next.js)

### Color Palette
- **Background**: `slate-950` (#020617) → `slate-900` (#0f172a)
- **Surface**: `slate-800` (#1e293b)
- **Border**: `slate-700` (#334155)
- **Text Primary**: `slate-50` (#f8fafc)
- **Text Secondary**: `slate-400` (#94a3b8)
- **Accent**: `violet-500` (#8b5cf6)
- **Accent Hover**: `violet-400`
- **Success**: `green-500` (#22c55e)
- **Warning**: `amber-500` (#f59e0b)
- **Error**: `red-500` (#ef4444)

### Typography
- **Headings**: Inter (700, 600)
- **Body**: Inter (400)
- **Monospace**: JetBrains Mono (code, addresses, hashes)

### Layout
- **Sidebar**: 256px fixed, collapsible on mobile
- **Header**: 64px, sticky, contains search + notifications
- **Content**: fluid, max-w-7xl centered
- **Cards**: rounded-xl, border slate-700, shadow-lg

### Component Library (shadcn/ui)
- Button, Card, Table, Badge, Dialog, Tooltip
- Chart (Recharts wrapper), DataTable (TanStack Table)
- Toast notifications, Command palette (⌘K)

### Responsive Breakpoints
- Mobile: < 768px (sidebar hidden, stack layout)
- Tablet: 768-1024px (sidebar collapsed)
- Desktop: > 1024px (full layout)

### Real-time Updates
- WebSocket connection for live data feeds
- Optimistic UI updates
- Skeleton loading states
- Auto-reconnect with exponential backoff

