"use client";

import { useEffect, useState } from "react";
import styles from "./tour.module.css";

export interface TourStep {
  id: string;
  selector: string;
  screen: "paste" | "workspace";
  tab?: "review" | "brief" | "questions" | "verdict" | "planner";
  markLabel: string;
  markKind?: "start" | "click";
  kicker: string;
  title: string;
  description: string;
  nextLabel: string;
}

export const TOUR_STEPS: TourStep[] = [
  {
    id: "home-start",
    selector: '[data-tour="tour-presets"]',
    screen: "paste",
    markLabel: "▶ START HERE · PICK BRIEF",
    markKind: "start",
    kicker: "STEP 1 OF 6 · START",
    title: "Pick a Test Brief or Paste Any Client Message",
    description:
      "Start by clicking a 1-click stress test (like Impossible Friday Trap $500) or pasting your client's raw request. Click Next to auto-load our demo trap brief.",
    nextLabel: "Load Demo & Next →",
  },
  {
    id: "home-analyse",
    selector: '[data-tour="tour-analyse"]',
    screen: "paste",
    markLabel: "👆 CLICK HERE NEXT",
    markKind: "click",
    kicker: "STEP 2 OF 6 · RUN QUADRA ENGINE",
    title: "Run All 4 AI Verification Engines in One Click",
    description:
      "Clicking Analyse runs Engine A+ (110-case DB & Dependency Graph), Engine B (Adaption AI), Engine C (PyTorch 99.9%), and Engine D (Feasibility Guard).",
    nextLabel: "Run Live Analysis →",
  },
  {
    id: "ws-review",
    selector: '[data-tour="tour-review-verdict"]',
    screen: "workspace",
    tab: "review",
    markLabel: "🔍 PROOF & TRAP GUARD",
    markKind: "click",
    kicker: "STEP 3 OF 6 · VERBATIM CHECK",
    title: "Word-for-Word Quote Locks + Reality Conflict Alert",
    description:
      "Green highlights prove every confirmed feature word-for-word. Engine D catches the Feasibility Conflict Trap (4.25x overload & +37h hidden dependencies) before you quote.",
    nextLabel: "Next: Client Pack →",
  },
  {
    id: "ws-pack",
    selector: '[data-tour="tour-client-pack"]',
    screen: "workspace",
    tab: "review",
    markLabel: "⚡ UPFRONT CLIENT PACK",
    markKind: "click",
    kicker: "STEP 4 OF 6 · READY TO SEND",
    title: "Live Readiness %, HTML Receipt & WhatsApp Composer",
    description:
      "No tab hunting needed: track live scope readiness, export a printable HTML Client Sign-Off Receipt, or switch Warm/Formal WhatsApp & Email replies in one click.",
    nextLabel: "Next: CSV ML & Graphs →",
  },
  {
    id: "ws-verdict",
    selector: '[data-tour="tour-feedback"]',
    screen: "workspace",
    tab: "verdict",
    markLabel: "📊 10K CSV ML LOOP",
    markKind: "click",
    kicker: "STEP 5 OF 6 · FEEDBACK & GRAPHS",
    title: "Telemetry Gauges, What-If Sandbox & 1–5★ CSV Loop",
    description:
      "Inspect live SVG gauges, simulate deadline/budget negotiations, review 10,000 mined CSV benchmarks (3.40★ → 4.93★), and append 1–5★ feedback into CSV.",
    nextLabel: "Next: Cost & Security →",
  },
  {
    id: "ws-planner",
    selector: '[data-tour="tour-planner"]',
    screen: "workspace",
    tab: "planner",
    markLabel: "🛡️ QUOTE & SECURITY",
    markKind: "click",
    kicker: "STEP 6 OF 6 · FINAL DELIVERABLE",
    title: "Direct Path Recommender, Cost Quote & Security Guide",
    description:
      "Pivot risky briefs to Path A Lean MVP, adjust Team FireFox INR/USD rates (+33% TBC buffer), follow the 4-Step Client IP Security Guide, and export a branded PDF.",
    nextLabel: "Finish Tour ✓",
  },
];

interface TriggerProps {
  onClick: () => void;
  variant?: "pill" | "floating";
  tone?: "default" | "hero";
  label?: string;
}

/** Aesthetic circled (i) trigger button usable in Nav, Topbar, or as a floating corner guide. */
export function CircledInfoTrigger({ onClick, variant = "pill", tone = "default", label = "How to use" }: TriggerProps) {
  if (variant === "floating") {
    return (
      <button
        type="button"
        className={styles.floatingTrigger}
        onClick={onClick}
        aria-label="How to use BriefReady — Start interactive guided tour"
        title="Click (i) for step-by-step guided walkthrough"
      >
        <span className={styles.floatingCircle} aria-hidden="true">
          i
        </span>
        <span>{label}</span>
      </button>
    );
  }
  return (
    <button
      type="button"
      className={tone === "hero" ? `${styles.infoPillBtn} ${styles.infoPillBtnHero}` : styles.infoPillBtn}
      onClick={onClick}
      aria-label="How to use BriefReady — Start interactive guided tour"
    >
      <span className={styles.infoCircleIcon} aria-hidden="true">
        i
      </span>
      <span>{label}</span>
    </button>
  );
}

interface TourProps {
  open: boolean;
  stepIndex: number;
  onStepChange: (nextIndex: number) => void;
  onClose: () => void;
}

interface RectBox {
  top: number;
  left: number;
  width: number;
  height: number;
}

export function GuidedTourOverlay({ open, stepIndex, onStepChange, onClose }: TourProps) {
  const [rect, setRect] = useState<RectBox | null>(null);
  const step = TOUR_STEPS[stepIndex];

  useEffect(() => {
    if (!open || !step) return;

    let rafId = 0;
    let cancelled = false;

    const findAndTrack = () => {
      if (cancelled) return;
      const el = document.querySelector(step.selector) as HTMLElement | null;
      if (el) {
        const r = el.getBoundingClientRect();
        setRect({
          top: Math.max(8, r.top - 6),
          left: Math.max(8, r.left - 6),
          width: Math.min(window.innerWidth - 16, r.width + 12),
          height: Math.min(window.innerHeight - 16, r.height + 12),
        });
      } else {
        setRect(null);
      }
      rafId = window.requestAnimationFrame(findAndTrack);
    };

    // Initial scroll into view once target mounts
    const scrollTimer = window.setInterval(() => {
      const el = document.querySelector(step.selector) as HTMLElement | null;
      if (el) {
        el.scrollIntoView({ behavior: "smooth", block: "center" });
        window.clearInterval(scrollTimer);
      }
    }, 120);

    rafId = window.requestAnimationFrame(findAndTrack);

    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);

    return () => {
      cancelled = true;
      window.cancelAnimationFrame(rafId);
      window.clearInterval(scrollTimer);
      window.removeEventListener("keydown", onKey);
    };
  }, [open, step, onClose]);

  if (!open || !step) return null;

  // Compute safe popover coordinates near spotlight box without ever clipping off-screen
  const popW = Math.min(390, typeof window !== "undefined" ? window.innerWidth - 24 : 390);
  const popH = 225;
  let popTop = 100;
  let popLeft = 24;

  if (typeof window !== "undefined") {
    if (rect) {
      const spaceBelow = window.innerHeight - (rect.top + rect.height);
      if (spaceBelow >= popH + 20) {
        popTop = rect.top + rect.height + 14;
      } else if (rect.top >= popH + 20) {
        popTop = rect.top - popH - 14;
      } else {
        popTop = Math.max(16, window.innerHeight - popH - 18);
      }
      popLeft = Math.min(Math.max(12, rect.left), window.innerWidth - popW - 12);
    } else {
      popTop = Math.max(24, (window.innerHeight - popH) / 2);
      popLeft = Math.max(12, (window.innerWidth - popW) / 2);
    }
  }

  return (
    <>
      <div className={styles.overlayCatcher} onClick={onClose} aria-hidden="true" />
      {rect && (
        <div
          className={styles.spotlightBox}
          style={{
            top: `${rect.top}px`,
            left: `${rect.left}px`,
            width: `${rect.width}px`,
            height: `${rect.height}px`,
          }}
          aria-hidden="true"
        >
          <span className={styles.markBadge} data-kind={step.markKind}>
            {step.markLabel}
          </span>
        </div>
      )}
      <div
        className={styles.popover}
        role="dialog"
        aria-modal="true"
        aria-label={step.title}
        style={{ top: `${popTop}px`, left: `${popLeft}px` }}
      >
        <div className={styles.popTop}>
          <span className={styles.popKicker}>{step.kicker}</span>
          <button type="button" className={styles.popClose} onClick={onClose}>
            Skip tour ✕
          </button>
        </div>
        <h3 className={styles.popTitle}>{step.title}</h3>
        <p className={styles.popDesc}>{step.description}</p>
        <div className={styles.popFoot}>
          <div className={styles.dots} role="tablist" aria-label="Tour steps">
            {TOUR_STEPS.map((st, idx) => (
              <button
                key={st.id}
                type="button"
                className={styles.dotBtn}
                data-active={idx === stepIndex || undefined}
                aria-label={`Jump to step ${idx + 1}: ${st.title}`}
                onClick={() => onStepChange(idx)}
              />
            ))}
          </div>
          <div className={styles.popActions}>
            {stepIndex > 0 && (
              <button type="button" className={styles.backBtn} onClick={() => onStepChange(stepIndex - 1)}>
                ← Back
              </button>
            )}
            <button
              type="button"
              className={styles.nextBtn}
              onClick={() => {
                if (stepIndex + 1 >= TOUR_STEPS.length) {
                  onClose();
                } else {
                  onStepChange(stepIndex + 1);
                }
              }}
            >
              {step.nextLabel}
            </button>
          </div>
        </div>
      </div>
    </>
  );
}
