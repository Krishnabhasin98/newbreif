import path from "node:path";
import type { NextConfig } from "next";

/**
 * Vercel Hobby Free Plan Ready Config:
 * - /api/[...path]/route.ts handles both local FastAPI proxying (when BRIEFREADY_API_URL
 *   is set) and built-in Vercel TypeScript serverless endpoints when deployed standalone.
 * - Excludes Python backend weights, 10k CSVs, scripts, and demo artifacts from serverless traces.
 */
const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  images: {
    unoptimized: true,
  },
  turbopack: {
    root: path.resolve(__dirname),
  },
  outputFileTracingExcludes: {
    "/api/**": [
      "./backend/**",
      "./datasets/**",
      "./artifacts/**",
      "./lab/**",
      "./scripts/**",
      "./dashboard/**",
      "./art/**",
    ],
  },
};

export default nextConfig;
