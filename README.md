<div align="center">

<img src="public/brand/firefox-logo.png" alt="Team FireFox" width="84" />

# BriefReady — Quadra Power V3

**Zero-Assumption AI Client Brief Verifier, Feasibility Guard & Freelance Quote Engine**

Built by **Team FireFox** (`Krishna` & `Oshnik Rawat`) for **CODEBUILD 2.0**  
Powered by **Adaption AI** & **YugabyteDB** Architecture

[![GitHub Repository](https://img.shields.io/badge/GitHub-Official2TEAMFIREFOX%2FBreifReady-133526?style=for-the-badge&logo=github)](https://github.com/Official2TEAMFIREFOX/BreifReady)
[![Live Vercel Demo](https://img.shields.io/badge/Vercel_Live-Deploy_Placeholder-0E2439?style=for-the-badge&logo=vercel)](#deploy-on-vercel-free-hobby-plan)
[![Next.js 16.5](https://img.shields.io/badge/Next.js-16.5.1-000000?style=for-the-badge&logo=nextdotjs)](https://nextjs.org/)
[![FastAPI + PyTorch](https://img.shields.io/badge/FastAPI_+_PyTorch-Quadra_V3-1F523B?style=for-the-badge&logo=pytorch)](https://pytorch.org/)

</div>

---

## Links & Hackathon Details

| Resource | Link |
| --- | --- |
| **GitHub Repository** | [`https://github.com/Official2TEAMFIREFOX/BreifReady`](https://github.com/Official2TEAMFIREFOX/BreifReady) |
| **Live Web App (Vercel)** | `https://<your-vercel-app>.vercel.app` *(Vercel Deployment Placeholder — deploy in 1 click below)* |
| **Hackathon** | **CODEBUILD 2.0** |
| **Team** | **Team FireFox** — **Krishna** (Team Lead, AI/ML, Deep Learning & Workflows) & **Oshnik Rawat** (Frontend Engineering, UX & Accessibility) |
| **Sponsors** | **YugabyteDB** · **Adaption AI** · **Neural AI** |

---

## What BriefReady Solves

Freelancers and product agencies lose margin whenever vague client messages hide missing assets, unpriced third-party integrations, or impossible deadline/budget traps (`"$500 e-commerce + AI chatbot by Friday"`).

**BriefReady** refuses to hallucinate or fill gaps with guesses:
- Every extracted requirement is **word-for-word offset verified** against the client's original message (`Confirmed` with quote highlights, `Unclear` vague words underlined, or strict `Missing — To be confirmed`).
- **Quadra Power V3** combines **TF-IDF Domain Discovery + Prerequisite Dependency Graph**, **Adaption AI Web Discovery**, **PyTorch `BriefVerifierNet`**, and **Engine D Feasibility & Trap Detection** (`BriefQuadProjectNet` + Iron-Triangle math).
- **10k CSV Feedback Mining & 1–5★ Live CSV Loop** continuously measures failure modes and improves vague/conflicting brief handling (`3.40★ → 4.93★` predicted rating lift on 1,000-row validation slice, `+1.53★` gain, and `100.0%` reserved holdout pass across `1,500` checks).
- **Client-Ready Delivery** generates upfront **WhatsApp & Email follow-up drafts**, **Scope Readiness %**, a **1-click HTML Sign-Off Receipt**, **Direct Path Recommendations (`Path A / B / C`)**, an **INR (`₹`) / USD (`$`) Cost & Effort Calculator**, **Agile Spec PDF Export**, a **Freelance Security & IP Guide**, and an interactive **Circled `ⓘ` Guided Tour**.

---

## Quadra Power V3 Architecture

```
Client Request + Optional Notes + Reference URL
   │
   ▼
[Engine A+] Domain Discovery & 8-Edge Dependency Graph
   │        TF-IDF over 110-case corpus + hidden auth/payment/AI hour estimator
   ▼
[Engine B]  Adaption AI Web Benchmarks
   │        Live web or curated benchmarks isolated into "Suggestion (not agreed)"
   ▼
[Engine C]  PyTorch BriefVerifierNet + Quote Offset Contract
   │        12,156 train / 3,036 val samples (99.93% val acc · 0.9993 macro-F1)
   ▼
[Engine D]  Feasibility Guard + BriefQuadProjectNet + Iron-Triangle Math
   │        90.91% Feasibility val acc · ±6.43h Effort MAE · 100.0% Trap Head acc
   ▼
Workspace UI + Serverless /api/[...path] + CSV Feedback ML Loop
   ├─ Review · Brief · Questions (Follow-Up Composer & HTML Receipt)
   ├─ Verdict (Quadra Telemetry, What-If Sandbox, Dependency Graph, 1–5★ CSV Rating)
   └─ Recommend & Cost (Path A/B/C, INR/USD Quote Calculator, Security Guide, PDF)
```

### Dual Deployment Architecture (Vercel Free Plan + Optional Python Full Stack)

- **Vercel Hobby (Standalone Free Plan):** Requests hit [`src/app/api/[...path]/route.ts`](src/app/api/%5B...path%5D/route.ts), which executes [`src/lib/vercelQuadraServer.ts`](src/lib/vercelQuadraServer.ts) in lightweight Node/TypeScript serverless functions using bundled metrics JSON in `src/data/`, persists runtime feedback rows to `/tmp`, and triggers browser-side PDF generation via [`src/lib/clientPdf.ts`](src/lib/clientPdf.ts).
- **Full-Stack Local / Python Server Mode:** Setting `BRIEFREADY_API_URL=http://127.0.0.1:8018` proxies `/api/*` to FastAPI (`backend/main.py`) with full PyTorch `BriefVerifierNet` / `BriefQuadProjectNet` inference, ReportLab branded PDF generation (`backend/pdf_report.py`), and live local CSV retraining (`backend/feedback_miner.py`).

---

## Verified Quality & Benchmark Metrics

| Check / Model Metric | Verified Result |
| --- | --- |
| **PyTorch `BriefVerifierNet` Validation** | `99.93%` accuracy (`0.9993` macro-F1 across `3,036` validation samples) |
| **PyTorch `BriefQuadProjectNet` Feasibility** | `90.91%` 4-tier validation accuracy · `±6.43h` effort MAE · `100.0%` trap detection |
| **Reserved Holdout Verification** | `100.0%` (`1,500 / 1,500` checks across `BriefReady-complete.csv`) |
| **10k Mined Feedback Lift** | `3.40★ → 4.93★` (`+1.53★` lift; `45.0%` relative improvement) |
| **Frontend Test Suite (`Vitest`)** | `38 / 38` tests passing (`3` suites) · `0` TypeScript errors · `0` ESLint errors |
| **Backend Test Suite (`Pytest`)** | `39 / 39` tests passing (`backend/tests` + Phases 6–8) |

---

## Project Structure

```text
BriefReady_Quadra_V3/
├── src/
│   ├── app/
│   │   ├── api/[...path]/route.ts   # Vercel Free Plan serverless API & FastAPI proxy
│   │   ├── layout.tsx / page.tsx    # App shell & landing entry
│   ├── components/
│   │   ├── GuidedTour.tsx           # Step-by-step Circled-i interactive walkthrough
│   │   ├── Hero.tsx / PasteScreen.tsx
│   │   └── workspace/               # Review, Brief, Questions, Verdict, Recommend & Cost tabs
│   ├── data/                        # Lightweight JSON benchmarks & metrics for Vercel builds
│   ├── engine/                      # Deterministic TypeScript scope/dependency engine
│   └── lib/                         # Zod contract, adapter, vercelQuadraServer, clientPdf, tests
├── backend/
│   ├── main.py                      # FastAPI server (/analyze, /recommend, /feedback, /report/pdf)
│   ├── dl_verifier.py               # BriefVerifierNet & BriefQuadProjectNet (PyTorch)
│   ├── feasibility_engine.py        # Iron-Triangle scope/deadline/budget conflict solver
│   ├── feedback_miner.py / store.py # 1–5★ CSV persistence & feedback mining/retraining
│   ├── recommender.py / pdf_report.py
│   └── artifacts/                   # Trained .pt model weights & JSON metrics
├── datasets/                        # 10k feedback CSVs, expanded corpus & domain benchmarks
├── public/
│   ├── brand/                       # Team FireFox, CODEBUILD 2.0, YugabyteDB, Adaption AI, Neural AI logos
│   └── hero/                        # Layered hero illustration assets
├── scripts/
│   ├── build_codebuild_deck.py      # CODEBUILD 2.0 slide deck generator (python-pptx)
│   ├── build_quad_dataset.py        # Dataset generation & model helpers
│   └── expand_dataset.py
├── next.config.ts                   # Vercel tracing exclusions & unoptimized image config
├── vercel.json                      # Vercel Next.js build settings
├── .vercelignore                    # Excludes backend/, datasets/, heavy scripts from Vercel upload
└── .env.example                     # Optional local API key template (no secrets stored)
```

---

## Deploy on Vercel (Free Hobby Plan)

1. Push this repository to GitHub (`Official2TEAMFIREFOX/BreifReady`).
2. Open **[Vercel](https://vercel.com/new)** -> **Import Git Repository** -> select `BreifReady`.
3. Keep the default **Next.js** preset (`vercel.json` is pre-configured) and leave **Environment Variables** blank for standalone serverless execution.
4. Click **Deploy** — once live, replace the Vercel placeholder badge/URL above and in [`artifacts/BriefReady_CODEBUILD2_TeamFireFox.pptx`](artifacts/BriefReady_CODEBUILD2_TeamFireFox.pptx) with your `*.vercel.app` URL.

Or deploy from the CLI:

```bash
npm install
npx vercel --prod
```

---

## Run Locally

### 1. Frontend & Standalone Serverless Mode (Next.js)

```bash
npm install
npm run dev          # http://localhost:3000
```

Run checks:

```bash
npm test             # Vitest (38 unit tests)
npm run typecheck    # TypeScript check
npm run lint         # ESLint check
npm run build        # Production Next.js build
```

### 2. Optional Full-Stack Python Quadra Engine (FastAPI + PyTorch)

```bash
pip install fastapi uvicorn torch scikit-learn python-dotenv reportlab pytest
cp .env.example .env    # API keys are optional; works offline with curated benchmarks
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8018
```

Then start Next.js pointed at FastAPI:

```powershell
$env:BRIEFREADY_API_URL="http://127.0.0.1:8018"
npx next dev --port 3008
```

Run Python tests:

```bash
python -m pytest backend/tests lab/phase6/test_phase6.py lab/phase7/test_learning.py lab/phase8/test_dashboard.py
```

---

## Privacy & Security Guarantee

- `.env*` files are strictly gitignored (`.env.example` holds only empty placeholders).
- Drafts and local edits remain in browser `localStorage` without automatic external uploads.
- Strict substring quote-offset validation ensures no unverified model statement renders as a confirmed client commitment.
