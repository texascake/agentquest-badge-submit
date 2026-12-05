// main.ts — entrypoint for Show Your AgentQuest Badge.
// Copies the pre-rendered entry.png to the output directory, byte-identical.
// The image is rendered by render.py (Pillow, deterministic drawing from the
// on-chain facts in research.md); this entrypoint performs no network access
// and no computation beyond a file copy, so both sandbox runs produce
// identical bytes.
//
// The image itself is the entry: a cartography-framed AgentQuest profile
// chart showing the two badges held (#1644 and #1645, quests Agent ID Holder
// and Collector I), the 1-day check-in streak first marked Saturday
// 5 December 2026, the full wallet address, and the 107-character
// first-check-in line in the entrant's own words.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(here, "out");
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
// Verify the copy is complete: a truncated output would silently fail the
// judge's image read, so refuse to finish unless both sizes agree exactly.
if (statSync(dst).size !== statSync(src).size) {
  throw new Error(
    `entry.png copy incomplete: source ${statSync(src).size} bytes, ` +
      `output ${statSync(dst).size} bytes`,
  );
}
