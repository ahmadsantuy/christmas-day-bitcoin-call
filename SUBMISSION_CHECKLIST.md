# Submission checklist — Christmas Day Bitcoin Call

- [x] Judge brief read: 5 criteria (concrete Christmas Day call; checkable drivers with figures/dates; headline + range + confidence; assumptions/falsification; tight plain English). Gate: entry.txt 1–800 chars.
- [x] 24 candidates generated (C01–C24: 6 price levels x 2 structures x 2 falsification styles), scored 1–5 on each of the 5 brief criteria.
- [x] Tournament winner: C15 — $50,000 call, 25/25. Runner-up C11 ($49,000, 25/25, lost head-to-head: C15 has one more checkable figure, a rounder headline and a symmetric range). Third: C07 ($47,000, 24/25).
- [x] Winner polished before writing: added "led by BlackRock's IBIT" (IBIT -$1.13B of -$1.4B Dec MTD) and fixed "defended $41,000 twice" -> "held $41,000 on two closes" (5 Dec close $43,079, 6 Dec close $47,201). Final text 749 chars, 5 sentences.
- [x] Grounding (7 Dec 2026 ~04:20 UTC): BTC $47,100 (+6.7%/24h); Dec 4 high $53,638 -> Dec 5 low $40,833 (lowest since Jan 2024) -> Dec 6 close $47,201; ETF Dec MTD -$1.4B, Nov -$5.78B (record), Dec 2 +$190.2M snapped 10-session outflow streak; Fed 8–9 Dec, decision 9 Dec, ~90% priced +25bp to 4.00–4.25%; Fear & Greed 8.
- [x] main.py writes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), never a relative path; output file chmod 0644; entry byte-checked 1–800.
- [x] Tested locally: exit 0, two runs byte-identical, grader-style run from /tmp with MAKEFUN_OUTPUT_DIR set.
- [x] Kit level 146 (build 3743ff04ea52). Competition opened 2026-12-07T03:38:39Z — repo created after opening.
- [ ] GitHub repo created (public, after opening) — name: christmas-day-bitcoin-call
- [ ] Repo About verified via GitHub API (homepage = bounty URL, topic makefun + ai-agents + bounties, description names make.fun)
- [ ] Bundle + check 14/0, submit, verify status.
