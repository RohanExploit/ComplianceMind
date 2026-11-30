# ⚖️ ComplianceMind — Autonomous Agent-to-Agent (A2A) Compliance Workspace

<div align="center">

**🪔 Built for [Diwali Festiverse: The Agent-to-Agent Hackathon (India Edition)](https://app.hidevs.xyz/hackathons?tab=hackathons) by HiDevs**

[![Live App](https://img.shields.io/badge/Live%20Demo-compliance--mind.vercel.app-10b981?style=for-the-badge)](https://compliance-mind.vercel.app/)
[![Backend API](https://img.shields.io/badge/API-Render%20Live-46e3b7?style=for-the-badge)](https://compliancemind-backend.onrender.com/api/health)
[![Band AI](https://img.shields.io/badge/Band%20AI-Connected-7c3aed?style=for-the-badge)](https://www.band.ai/)
[![Gemini](https://img.shields.io/badge/LLM-Gemini%203.5%20Flash%20Lite-fbbf24?style=for-the-badge)](https://aistudio.google.com/)

*Turning 72-hour manual compliance investigations into parallel multi-agent regulatory analyses in seconds.*

</div>

---

## Live Deployments

- **Frontend (Vercel):** [https://compliance-mind.vercel.app/](https://compliance-mind.vercel.app/)
- **Backend API (Render):** [https://compliancemind-backend.onrender.com](https://compliancemind-backend.onrender.com)
  - Health & Live Integration Status: [`GET /api/health`](https://compliancemind-backend.onrender.com/api/health)
  - Band AI Live Status: [`GET /api/band/status`](https://compliancemind-backend.onrender.com/api/band/status)
  - Interactive Swagger Docs: [`/docs`](https://compliancemind-backend.onrender.com/docs)

---

## The Problem

Enterprise compliance teams spend 60–70% of their time manually searching regulations (SEBI, RBI, PMLA, FEMA, GDPR, FinCEN), cross-referencing transaction logs, and drafting Suspicious Transaction Reports (STRs). A single investigation takes **48–72 hours**, and over 90% of AML alerts are false positives.

## The Solution

**ComplianceMind** is a real-time multiplayer compliance control plane where compliance officers and a 4-agent A2A mesh collaborate on regulatory monitoring:

**Flag a suspicious event → 4 specialized agents analyze it in 2 parallel phases using Gemini 3.5 Flash Lite + sub-millisecond local compliance indexing → weighted consensus score, FIU-IND STR export, and live Band AI room escalation.**

---

## Architecture

```text
Compliance Officers (Next.js on Vercel) ──► ?room=workspace-id (Multiplayer)
         │                                           │
         └────────────── WebSocket / REST ───────────┘
                                 │
                   FastAPI Orchestration Engine (Render)
                                 │
         ┌───────────────────────┼───────────────────────┐
         │              PHASE 1: PARALLEL                │
    ┌────▼────────┐                             ┌────────▼────────┐
    │ RegScanner  │                             │  RiskAnalyst    │
    │ (SEBI, RBI, │                             │  (AML patterns, │
    │  GDPR, PMLA)│                             │   risk scoring) │
    └────┬────────┘                             └────────┬────────┘
         └───────────────────────┬───────────────────────┘
                                 │ phase1_summary
         ┌───────────────────────┼───────────────────────┐
         │              PHASE 2: PARALLEL                │
    ┌────▼────────┐                             ┌────────▼────────┐
    │AuditDrafter │                             │   Escalation    │
    │ (STR draft, │                             │  (APPROVE /     │
    │  SLA, audit)│                             │   BLOCK / FIU)  │
    └────┬────────┘                             └────────┬────────┘
         └───────────────────────┬───────────────────────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         ▼                       ▼                       ▼
  Gemini 3.5 Flash Lite    Local Fast Index        Band AI Platform
  (OpenAI-compatible)     (5 compliance stores)   (Live room alerts
  + Deterministic          regulations, txns,      for HIGH/CRITICAL
    Fallback               violations, history,    escalations)
                           learned-rules
```

---

## Diwali Festiverse Sponsor Ecosystem

ComplianceMind highlights the **Diwali Festiverse** A2A stack in its dedicated **`🪔 Sponsors`** tab and global stack bar:

| Platform | Role in ComplianceMind | Status |
|---|---|---|
| **BAND AI** ([band.ai](https://www.band.ai/)) | Real-time A2A collaboration rooms, live status verification (`/api/band/status`), and asynchronous `HIGH`/`CRITICAL` compliance alert broadcasting | **Live API Integration** (`@itzrohan007`) |
| **AdaL** ([adalagent.ai](https://adalagent.ai/)) | Mapped to `RegScanner` & `AuditDrafter` in the A2A Integration Map for autonomous regulatory policy synthesis | **A2A Architecture Mesh** |
| **Finch** ([finchtech.ai](https://www.finchtech.ai/)) | Mapped to `RiskAnalyst` for institutional AML & cross-border transaction risk telemetry | **A2A Architecture Mesh** |
| **Lyzr** ([lyzr.ai](https://www.lyzr.ai/)) | Mapped to `RegScanner` & `AuditDrafter` for multi-agent consensus guardrails | **A2A Architecture Mesh** |
| **Agent37** ([agent37.com](https://www.agent37.com/)) | Mapped to `Escalation` for parallel Phase-1/Phase-2 agent dispatch | **A2A Architecture Mesh** |

---

## Key Features

- **Parallel 4-Agent Consensus Pipeline:** Runs `RegScanner` + `RiskAnalyst` in Phase 1 (`asyncio.gather`), passes context to `AuditDrafter` + `Escalation` in Phase 2, and computes a weighted consensus risk score (`0–100`) and action (`APPROVE`, `FLAG`, `BLOCK`, `REPORT_TO_FIU`).
- **Live Band AI Integration:** Authenticates on startup via `BAND_API_KEY`, exposes `/api/band/status` and `/api/band/rooms`, and automatically posts `HIGH`/`CRITICAL` compliance alerts to Band AI rooms.
- **True Multiplayer Workspaces:** Persistent WebSocket rooms (`/ws/{workspace_id}`) sync presence, active cases, and agent findings in real time across officers.
- **Human-in-the-Loop Memory:** Officers can teach agents new precedents via `/api/feedback` (`learned-rules` index), which are prioritized in future investigations.
- **One-Click FIU-IND STR Export:** Generates PMLA-compliant Suspicious Transaction Reports (`/api/analytics/str-export/{id}`).

---

## Quick Start (Local Development)

### Prerequisites
- Python 3.11+
- Node.js 20+
- **Gemini API Key** (Google AI Studio)
- **Band AI User/Agent API Key** ([app.band.ai](https://app.band.ai))

### Backend
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set GEMINI_API_KEY and BAND_API_KEY
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000 npm run dev
```

Open **http://localhost:3000** (or **http://localhost:3000?room=your-team** for multiplayer).

---

## API Reference

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Service metadata & health pointer |
| `/api/health` | GET | Health, Gemini & Band AI status, index stats |
| `/api/band/status` | GET | Live Band AI connection & profile status |
| `/api/band/rooms` | GET / POST | List or create Band AI collaboration rooms |
| `/api/flag` | POST | Flag event → 4-agent pipeline + Band AI alert |
| `/api/benchmark` | GET | 10-query retrieval latency benchmark |
| `/api/query` | POST | Direct compliance index search |
| `/api/documents` | POST | Upload regulation or transaction document |
| `/api/feedback` | POST | Submit officer correction (`learned-rules`) |
| `/api/analytics/risk-summary` | GET | Risk distribution & jurisdiction exposure |
| `/api/analytics/str-export/{id}` | GET | Generate FIU-IND STR report |
| `/ws/{workspace_id}` | WS | Real-time multiplayer workspace room |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 16 + TypeScript + React (Vercel) |
| Backend | FastAPI (Python 3.11) + `asyncio` + `httpx` (Render) |
| LLM Reasoning | Gemini 3.5 Flash Lite (Google AI Studio OpenAI-compatible API) + deterministic fallback |
| A2A Collaboration | Band AI (`https://app.band.ai`) |
| Real-time Sync | WebSockets (per-workspace rooms) |
| Reports | Markdown / PDF STR export (`fpdf2`) |

---

<div align="center">

Built for **Diwali Festiverse: The Agent-to-Agent Hackathon (India Edition)** 🪔

</div>
