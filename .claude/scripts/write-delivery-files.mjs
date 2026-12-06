// Role: write the Phase 5 delivery settings into a generated Python/PySide6 app, from the template
//   .claude/templates/delivery/settings.delivered.json: <root>/.claude/settings.json.
// Inputs: <root> [--sf]
//   --sf  adds "Bash(sf:*)" to the allow list (Salesforce CLI integration on).
// Outputs: stdout = one "written <path>" line. An existing file is overwritten (Phase 5 replayed).
// Exit codes: 0 file written, 4 invalid argument, missing root or missing template.
// Command replaced: /python-p5-development, delivery files, ".claude/settings.json" deliverable.
// Example: node .claude/scripts/write-delivery-files.mjs C:\projects\MyApp --sf

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const KNOWN = new Set(["--sf"]);
const args = process.argv.slice(2);
const root = args.find((a) => !a.startsWith("--"));
const flags = args.filter((a) => a.startsWith("--"));
const unknown = flags.filter((f) => !KNOWN.has(f));
if (!root || !existsSync(root) || unknown.length > 0 || args.filter((a) => !a.startsWith("--")).length !== 1) {
  if (unknown.length > 0) console.error(`Unknown option: ${unknown.join(" ")}`);
  console.error("Usage: write-delivery-files.mjs <root> [--sf]");
  process.exit(4);
}

const settingsTemplate = join(dirname(fileURLToPath(import.meta.url)), "..", "templates", "delivery", "settings.delivered.json");
if (!existsSync(settingsTemplate)) {
  console.error(`Template not found: ${settingsTemplate}`);
  process.exit(4);
}

const settings = JSON.parse(readFileSync(settingsTemplate, "utf8"));
if (flags.includes("--sf")) {
  // Insert after the last Bash(...) entry so the stack tools stay grouped.
  const allow = settings.permissions.allow;
  const lastBash = allow.reduce((idx, entry, i) => (entry.startsWith("Bash(") ? i : idx), -1);
  allow.splice(lastBash + 1, 0, "Bash(sf:*)");
}

const settingsPath = join(root, ".claude", "settings.json");
mkdirSync(dirname(settingsPath), { recursive: true });
writeFileSync(settingsPath, `${JSON.stringify(settings, null, 2)}\n`, "utf8");
console.log(`written ${settingsPath}`);
