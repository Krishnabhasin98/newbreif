import { NextRequest, NextResponse } from "next/server";
import {
  handleAnalyze,
  handleFeedbackCsvGet,
  handleFeedbackMiningGet,
  handleFeedbackPost,
  handleHealth,
  handleReanalyze,
  handleRecommend,
} from "@/lib/vercelQuadraServer";

const UPSTREAM = process.env.BRIEFREADY_API_URL?.replace(/\/$/, "");

async function tryProxy(req: NextRequest, subpath: string, bodyText?: string): Promise<NextResponse | null> {
  if (!UPSTREAM) return null;
  const controller = new AbortController();
  const timeoutMs = subpath === "health" ? 1800 : 18000;
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(`${UPSTREAM}/api/${subpath}`, {
      method: req.method,
      headers: { "Content-Type": req.headers.get("content-type") ?? "application/json" },
      body: req.method === "POST" ? bodyText : undefined,
      signal: controller.signal,
    });
    const buf = await res.arrayBuffer();
    const outHeaders = new Headers();
    const ct = res.headers.get("content-type");
    if (ct) outHeaders.set("Content-Type", ct);
    const cd = res.headers.get("content-disposition");
    if (cd) outHeaders.set("Content-Disposition", cd);
    return new NextResponse(buf, { status: res.status, headers: outHeaders });
  } catch {
    return null;
  } finally {
    clearTimeout(timer);
  }
}

export async function GET(
  req: NextRequest,
  context: { params: Promise<{ path: string[] }> },
): Promise<NextResponse> {
  const { path } = await context.params;
  const subpath = path.join("/");

  const proxied = await tryProxy(req, subpath);
  if (proxied) return proxied;

  if (subpath === "health") {
    return NextResponse.json(handleHealth());
  }
  if (subpath === "feedback/mining") {
    return NextResponse.json(handleFeedbackMiningGet());
  }
  if (subpath === "feedback/csv") {
    return new NextResponse(handleFeedbackCsvGet(), {
      status: 200,
      headers: {
        "Content-Type": "text/csv; charset=utf-8",
        "Content-Disposition": 'attachment; filename="briefready_feedback_submissions.csv"',
      },
    });
  }
  return NextResponse.json({ detail: `Unknown API route: /api/${subpath}` }, { status: 404 });
}

export async function POST(
  req: NextRequest,
  context: { params: Promise<{ path: string[] }> },
): Promise<NextResponse> {
  const { path } = await context.params;
  const subpath = path.join("/");
  const bodyText = await req.text().catch(() => "");

  const proxied = await tryProxy(req, subpath, bodyText);
  if (proxied) return proxied;

  let body: Record<string, unknown> = {};
  try {
    body = bodyText ? (JSON.parse(bodyText) as Record<string, unknown>) : {};
  } catch {
    return NextResponse.json({ detail: "Invalid JSON payload" }, { status: 400 });
  }

  if (subpath === "analyze") {
    return NextResponse.json(handleAnalyze(body));
  }
  if (subpath === "reanalyze") {
    return NextResponse.json(handleReanalyze(body));
  }
  if (subpath === "recommend") {
    return NextResponse.json(handleRecommend(body));
  }
  if (subpath === "feedback") {
    return NextResponse.json(handleFeedbackPost(body));
  }
  if (subpath === "feedback/retrain") {
    return NextResponse.json({ status: "retrained-edge-cache", mining: handleFeedbackMiningGet() });
  }
  if (subpath === "feedback/corrections") {
    return NextResponse.json({ accepted: true });
  }
  if (subpath === "report/pdf") {
    // Signal client exportWorkspacePdf() to invoke pure-TypeScript branded PDF generator
    return NextResponse.json({ detail: "Use client PDF builder on Vercel Hobby" }, { status: 501 });
  }
  return NextResponse.json({ detail: `Unknown API route: /api/${subpath}` }, { status: 404 });
}
