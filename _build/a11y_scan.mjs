#!/usr/bin/env node
import http from "http";
import fs from "fs";
import path from "path";
import { createRequire } from "module";
import { fileURLToPath } from "url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const require = createRequire("/tmp/package.json");
const { chromium } = require("playwright");
const axeSource = fs.readFileSync(
  path.join("/tmp/node_modules/axe-core/axe.min.js"),
  "utf8"
);

function startStaticServer(root, port) {
  const types = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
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
    res.writeHead(200, { "Content-Type": types[path.extname(filePath)] || "application/octet-stream" });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => server.listen(port, "127.0.0.1", () => resolve(server)));
}

const pages = ["/", "/privacy/", "/cars/toyota/rav4/2023/", "/fitment/"];
const server = await startStaticServer(ROOT, 8766);
const browser = await chromium.launch({ headless: true });
const results = [];

for (const p of pages) {
  const page = await browser.newPage();
  await page.goto("http://127.0.0.1:8766" + p, { waitUntil: "networkidle" });
  await page.addScriptTag({ content: axeSource });
  const axe = await page.evaluate(async () => {
    // eslint-disable-next-line no-undef
    return await axe.run(document, {
      runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] },
    });
  });
  results.push({
    path: p,
    violations: axe.violations.map((v) => ({
      id: v.id,
      impact: v.impact,
      help: v.help,
      nodes: v.nodes.length,
    })),
    passes: axe.passes.length,
    incomplete: axe.incomplete.length,
  });
  await page.close();
}

await browser.close();
server.close();
const outPath = path.join(ROOT, "_build", "a11y_scan_results.json");
fs.writeFileSync(outPath, JSON.stringify({ standard: "axe-core WCAG 2.2 AA tags where available", results }, null, 2));
const serious = results.flatMap((r) =>
  r.violations
    .filter((v) => ["critical", "serious"].includes(v.impact))
    .map((v) => `${r.path}: ${v.id} (${v.impact})`)
);
console.log(JSON.stringify({ outPath, serious, summary: results.map((r) => ({ path: r.path, violations: r.violations.length })) }, null, 2));
process.exit(0);
