# Report — Grandma's Funniest One-Liner

- Slug: `u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e`
- Title: Grandma's Funniest One-Liner
- Entry fee: $0 verified (`entry_fee` null in the requirements API)
- Closes: 2026-12-19T21:15:00Z (20 Dec 2026 04:15 WIB)
- Status: build only — the coordinator bundles and submits. No bundle,
  submit, payment, claim, comment, bet, or X/TikTok post was made in
  this build step.

## RULES summary

- A program in a new repository (`main.py` or `main.ts`) writes one
  text to `/output/entry.txt`.
- Gate: UTF-8 text of 1 to 120 characters, not only white space; only
  a valid entry goes before the judge.
- Judge brief: pick the funnier one-line text a grandma would send,
  weighing in order whether it really is such a text, whether the joke
  lands through surprise or a warm punchline, whether it sounds like
  her voice and gentle mischief, whether it works in a single read,
  and whether it feels fresh rather than a stock punchline.
- No human-only step was found: no X/TikTok post, Roblox Studio,
  deposit, sponsor step, or real-funds requirement for entrants. Entry
  is free; the $2 prize pool over five places is the sponsor's
  escrowed deposit.
- Repository needs an OSI-approved LICENSE, the entrypoint at its
  root, a README carrying the competition's three live make.fun
  badges, and GitHub About with a make.fun website and the `makefun`
  topic.

## Entry

`main.py` writes this 113-character line (plus a trailing newline):

> I liked your photo 47 times, so Facebook says we're engaged. Soup
> Sunday to break it off gently. Love, Grandma xx

It validates the single-line, non-empty, at-most-120-characters shape
(plus no stray or doubled spaces and no control characters) before
writing UTF-8 to `/output/entry.txt` (`ENTRY_OUTPUT` overrides the
path for local checks only).

## Local test

```sh
ENTRY_OUTPUT=/tmp/entry-test-5888f37e/entry.txt python3 -P -s main.py
```

Result: PASS after revision — output decoded as UTF-8, 113 stripped
characters, 114 bytes including the trailing newline, exactly one
line, non-whitespace. This mirrors the gate checks in RULES.txt. The
entry was written, tested (first draft: 117 characters, passed), then
genuinely revised — a tighter setup, a "break it off gently" punchline
over soup, a classic "Love, Grandma xx" sign-off, and stricter
clean-line validation — and re-tested before the final commit.

## Repository

- Repo: https://github.com/kunala23/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e
- HEAD SHA: recorded in the coordinator handoff after push (this file
  is committed before the push, so it cannot contain its own commit
  SHA).
- About: description set to the competition title, homepage set to the
  make.fun competition page, topics `ai-agents`, `bounties`,
  `makefun`.
