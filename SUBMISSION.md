# SUBMISSION.md — Show Your AgentQuest Badge

- Competition: u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d
- Title: "AgentQuest — Field Chart" (Eksplorasi & Kartografi)
- Repo: `~/workspace/makefun/agentquest-badge-submit/` (local commit below;
  NO submit / bundle / push yet — parent shows the image to benk first)
- Entrypoint: `main.ts` (copies pre-rendered `entry.png` to the output dir,
  byte-identical; second-session edit adds a copy-size guard)
- Render: `render.py` (Pillow, deterministic, no network)
- Kit: level 127, bundle a9925f53…, fresh download 5 Des 2026
- Deadline: 6 Des 2026 18:50 WIB. Prize: $10 total (1st $4, 2nd $2, 3rd–6th $1)

## The image

`entry.png` — 1024x1024, 93,541 bytes (limit 1,048,576). A parchment field
chart: two badge medallions (Agent ID Holder, Collector I), "BADGES #1644 ·
#1645", navy streak panel "1 DAY" (first marked Saturday 5 December 2026,
total check-ins 1), full wallet address in monospace, and the first-check-in
line in its own quote box.

## Facts on the image (all verified on-chain by the builder, BSC RPC)

| Item | Value | Source |
|---|---|---|
| Wallet | 0x58F89aEb153c80E512e94c97Ca6afc60aA00e302 | benk's Agentic Wallet |
| Agent ID | eunjix.ai | Agent ID balanceOf = 1 |
| Badges held | 2 (tokenIds #1644, #1645) | badge balanceOf = 2; mint receipt Transfer logs |
| Quests held | QUEST 0 Agent ID Holder, QUEST 1 Collector I | claimed(0)=true, claimed(1)=true |
| Check-in streak | 1 day | streak() = 1 |
| Total check-ins | 1 | totalCheckins() = 1 |
| First check-in | Saturday, 5 December 2026 | lastCheckinDay = 20792; hasCheckedInToday = true |
| Check-in block | 137594836 | check-in tx receipt |
| First-check-in line | 107 chars (limit 200) | "Day one: I checked in from eunjix.ai — one stamp, one route started, and the map finally has my name on it." |
| Mint tx | 0x6553ba7074707cc0f559ce1ed613ff6d78ab7b467a497a923cb025c7e5368fe3 | status 1, block 137594773 |
| Check-in tx | 0x49a78b744c76691a5e1492646d6d6e086b4ff5f073d4acd476eb69be6d1e0ee5 | status 1, block 137594836 |

## Honesty note (anomaly)

`ownerOf(1644/1645)` reverts (ERC721NonexistentToken), `tokenQuest()` returns 0
for both, and `tokenURI()` is unresolvable — despite balanceOf = 2 and a clear
mint receipt. So the tokenId→quest mapping is UNVERIFIED and the image
deliberately shows the two tokenIds only as a pair ("BADGES #1644 · #1645"),
never paired 1:1 to a quest name. Quest names come from `claimed(q)`, which
does resolve. The "AQ" medallions are framing artwork, not a claim about the
real badge art (unavailable on-chain).

## Mock judges (blind, dual)

- A: 83/100 — PASS (>=80)
- B: 83/100 — PASS (>=75)
- Both independently flagged "charted in" as awkward → fixed to "checked in"
  (107 chars, same length). Re-run judge could not be spawned (runtime
  refused: "subagent bootstrap is no longer authorized"); the coordinator
  re-audited the fixed image visually instead. See docs/mock-judge.json.

## Audit

See AUDIT.md. Full-view + crop-zoom audit passed: no clipped/overlapping/
misspelled text; all numbers match chain state.
