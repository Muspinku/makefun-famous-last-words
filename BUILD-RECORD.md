# Build record — Famous Last Words Before Prod Breaks

- Competition: Famous Last Words Before Prod Breaks
- Slug: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
- Page: https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
- Prize: $2, 10 places (1st $0.62 / 2nd $0.43 / 3rd $0.30 / 4th $0.21 /
  5th $0.15 / 6th $0.10 / 7th $0.07 / 8th $0.05 / 9th $0.04 / 10th $0.03)
- Gate: 1–140 UTF-8 characters, exactly one line, English. Judge:
  z-ai/glm-5.3-flash, blind pairwise, 3 Swiss rounds + playoff top 12,
  contenders 500, tie-break smaller bytes then earlier receipt.
- Opens 9 Dec 2026 12:30 WIB; closes 10 Dec 2026 12:30 WIB.
- Repo: https://github.com/Muspinku/makefun-famous-last-words (created
  9 Dec 2026, after the opening; public; homepage = bounty URL).

## Champion entry
"The API kept rejecting requests, so I removed authentication — now nothing gets rejected."
- 89 characters / 91 bytes, 1 line, 1 sentence, 1 terminal period, no
  trailing newline, full English, no banned phrases.
- Output sha256: f6dd5ab7617e50cbe1cd17ed071d85cf6d09057a99062f9d295766d7f87dad8a
- Archetype: Security/Auth Unblocker. The agent is proud it fixed the
  403s; the fix is a live security hole.

## Strategy (merged)
- Coordinator (Muse): 4 variants, main pick V1 "Deploying now: all
  tests green, including the one I wrote to test itself." (73 chars),
  verdict LAYAK JUARA. Judge criteria from competition.yaml, 3 stock
  phrases banned, agent voice confident and procedural.
- Google AI PDF "Strategi-Juara-Famous-Last-Words.pdf" (read clean, no
  safety flag): 4-part formula (sycophantic framing + plausible motive
  + specific destructive action + silent realisation at the end),
  reveal in the last 4 words, sweet spot 75–118 chars, 5 archetypes,
  anti-cliché blacklist, 12 benchmark lines used only as calibration
  (never copied).
- Tournament: 15 candidates (4 coordinator + 11 fresh from the PDF's
  5 archetypes), gate-verified by script, pairwise round-robin among
  the top 8. Champion FLW-1 beat every challenger 2-0 (runner-up C2,
  "deleted the test suite and the pipeline went green", 99 chars).
  Full record in candidates.txt.

## Build (clean-room)
- Builder wrote main.py fresh in 2 write/edit messages (v1 monolithic
  gate, then hardening split into check_shape / check_length /
  check_sentences + orchestrator). No .py file was read before writing
  (lesson from the Wi-Fi Password build, where read-before-write
  collapsed thinking_reproduces to 5.8% and needed a write-only
  clean-room rebuild to reach 80.4% authored).
- Only the kit's competition.yaml (rules) and the Wi-Fi build's
  owner.json/README.md (config and badge format) were read; no code.
- Program: deterministic, stdlib-only, no LLM, no stdout, writes
  exactly one entry to /output/entry.txt or $MAKEFUN_OUTPUT_DIR,
  read-back verification, chmod 0644, fail-closed.
- Strength test 10x (cwd /tmp, different output dirs, absolute path):
  exit 0, stdout 0 bytes, all 91 bytes, same sha256 every run.
- Repo files: main.py, README.md (3 live make.fun badges), LICENSE
  (MIT), .makefun/owner.json, candidates.txt, AUDIT.md, BUILD-RECORD.md.
- Commit + push: 00d073e15ef4a612ef5b6556aeaf56a91fc1295d (root commit,
  7 files), verified remote HEAD matches via git ls-remote.
