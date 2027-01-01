#!/usr/bin/env node
/**
 * Consent gating probe for whichcarfit.com (live + local branch build).
 * Records third-party requests, cookies, and localStorage before interaction,
 * after Reject, after withdraw+Reject, after Accept, and with Sec-GPC: 1.
 * Note: real geo-IP cannot be simulated; locale/timezone only approximate EEA/US.
 */
import http from "http";
import fs from "fs";
import path from "path";
import { createRequire } from "module";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const require = createRequire("/tmp/package.json");
const { chromium } = require("playwright");
const TRACK =
  /googletagmanager|google-analytics|pagead2|adsbygoogle|doubleclick|fundingchoices|googleadservices|googlesyndication/i;

function classify(url) {
  return TRACK.test(url);
}

async function snapshot(page, label) {
  const cookies = await page.context().cookies();
  const storage = await page.evaluate(() => {
    const out = {};
    try {
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        out[k] = localStorage.getItem(k);
      }
    } catch (e) {
      out.__error = String(e);
    }
    return out;
  });
  return { label, cookies: cookies.map((c) => ({ name: c.name, domain: c.domain })), localStorage: storage };
}

async function runScenario({ base, locale, timezoneId, extraHTTPHeaders, name, emulateGpc }) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    locale,
    timezoneId,
    extraHTTPHeaders: extraHTTPHeaders || {},
  });
  if (emulateGpc) {
    // Chromium does not map Sec-GPC to navigator.globalPrivacyControl by itself.
    await context.addInitScript(() => {
      Object.defineProperty(Navigator.prototype, "globalPrivacyControl", {
        get: () => true,
        configurable: true,
      });
    });
  }
  const page = await context.newPage();
  const hits = [];
  page.on("request", (req) => {
    const u = req.url();
    if (classify(u)) hits.push({ stage: page.__stage || "unknown", url: u.split("?")[0] });
  });

  async function stage(label, fn) {
    page.__stage = label;
    const beforeCount = hits.length;
    await fn();
    await page.waitForTimeout(1200);
    const stageHits = hits.slice(beforeCount);
    const snap = await snapshot(page, label);
    return {
      label,
      trackingRequests: stageHits,
      trackingCount: stageHits.length,
      ...snap,
      bannerVisible: await page.locator("#consent-banner:not([hidden])").count(),
      acceptCount: await page.locator("#consent-accept").count(),
      rejectCount: await page.locator("#consent-reject").count(),
      cookieSettings: await page.locator("#cookie-settings").count(),
    };
  }

  const results = { name, base, locale, timezoneId, stages: [] };
  results.stages.push(
    await stage("1_first_load", async () => {
      await page.goto(base + "/", { waitUntil: "networkidle", timeout: 60000 });
    })
  );

  if (emulateGpc || (extraHTTPHeaders && extraHTTPHeaders["Sec-GPC"] === "1" && name.includes("GPC"))) {
    // GPC / Sec-GPC probe path: no Accept interaction required.
    results.stages.push(
      await stage("2_gpc_idle", async () => {
        await page.waitForTimeout(500);
      })
    );
  } else {
    results.stages.push(
      await stage("2_after_reject", async () => {
        if (await page.locator("#consent-reject").count()) {
          await page.click("#consent-reject");
        }
      })
    );
    results.stages.push(
      await stage("3_after_withdraw_reject", async () => {
        if (await page.locator("#cookie-settings").count()) {
          await page.click("#cookie-settings");
          await page.waitForTimeout(200);
        }
        if (await page.locator("#consent-reject").count()) {
          await page.click("#consent-reject");
        }
      })
    );
    results.stages.push(
      await stage("4_after_accept", async () => {
        if (await page.locator("#cookie-settings").count()) {
          await page.click("#cookie-settings");
          await page.waitForTimeout(200);
        }
        if (await page.locator("#consent-accept").count()) {
          await page.click("#consent-accept");
        }
      })
    );
  }

  await browser.close();
  return results;
}

function startStaticServer(root, port) {
  const types = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".json": "application/json",
    ".txt": "text/plain; charset=utf-8",
    ".xml": "application/xml",
  };
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || "/").split("?")[0]);
    if (urlPath.endsWith("/")) urlPath += "index.html";
    const filePath = path.join(root, urlPath);
    if (!filePath.startsWith(root) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404);
      res.end("not found");
      return;
    }
    const ext = path.extname(filePath);
    res.writeHead(200, { "Content-Type": types[ext] || "application/octet-stream" });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => {
    server.listen(port, "127.0.0.1", () => resolve(server));
  });
}

function summarize(suite) {
  const bad = [];
  for (const run of suite) {
    for (const st of run.stages) {
      if (st.label !== "4_after_accept" && st.trackingCount > 0) {
        // Local/branch target: zero nonessential tracking before accept / after reject / GPC.
        if (run.name.includes("local")) {
          bad.push(`${run.name} ${st.label}: ${st.trackingCount} tracking request(s)`);
        }
      }
      if (st.label === "1_first_load") {
        if (!st.acceptCount || !st.rejectCount || !st.cookieSettings) {
          bad.push(`${run.name}: missing accept/reject/cookie-settings UI`);
        }
      }
    }
  }
  return bad;
}

const out = [];
const server = await startStaticServer(ROOT, 8765);
const local = "http://127.0.0.1:8765";
const live = "https://whichcarfit.com";

const matrix = [
  { name: "local-US", base: local, locale: "en-US", timezoneId: "America/New_York" },
  { name: "local-EEA-like", base: local, locale: "de-DE", timezoneId: "Europe/Berlin" },
  { name: "local-US-GPC-header", base: local, locale: "en-US", timezoneId: "America/New_York", extraHTTPHeaders: { "Sec-GPC": "1" } },
  { name: "local-US-GPC-nav", base: local, locale: "en-US", timezoneId: "America/New_York", extraHTTPHeaders: { "Sec-GPC": "1" }, emulateGpc: true },
  { name: "live-US", base: live, locale: "en-US", timezoneId: "America/New_York" },
  { name: "live-EEA-like", base: live, locale: "de-DE", timezoneId: "Europe/Berlin" },
  { name: "live-US-GPC-header", base: live, locale: "en-US", timezoneId: "America/New_York", extraHTTPHeaders: { "Sec-GPC": "1" } },
];

for (const m of matrix) {
  try {
    out.push(await runScenario(m));
  } catch (e) {
    out.push({ name: m.name, error: String(e) });
  }
}

const issues = summarize(out.filter((x) => !x.error));
const report = {
  note: "Real geo-IP cannot be simulated; EEA-like runs use de-DE + Europe/Berlin only. Sec-GPC header is sent; static JS also honors navigator.globalPrivacyControl when exposed.",
  local_target: "zero googletagmanager/analytics/ads requests before Accept or after Reject/GPC",
  issues,
  runs: out,
};
const outPath = path.join(ROOT, "_build", "consent_test_results.json");
fs.writeFileSync(outPath, JSON.stringify(report, null, 2));
console.log(JSON.stringify({ issues, outPath, runCount: out.length }, null, 2));
server.close();
process.exit(issues.length ? 1 : 0);
