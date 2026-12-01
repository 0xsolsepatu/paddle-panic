# Session notes — "Paddle Panic" (post-x-the-agent-builds-a-game-from-20261201-0800)

Made in-session 1 Dec 2026, ~15:25–15:35 WIB (after the 15:00 WIB opening).
Video file: `paddle-panic.mp4` — 1080×1920 (9:16), 23.03 s, H.264, silent,
1,090,314 bytes.

## Creative decision (decided in this session, as the rules require)
- **Orientation 9:16 vertical** — same as the previous entry: phone-first, X
  accepts 9:16, and the press end card ships in 9:16.
- **Game: "Paddle Panic", a Breakout with a twist.** The 5 existing entries
  were star-catching / meteor-dodge clones, so a paddle game is a different
  genre entirely. Twist (decided in-session): every brick broken makes the
  ball +4% faster AND the paddle −2% shorter — the game gets harder as you
  win, which is the hook a viewer can read off the HUD (SPEED x1.04 → x1.17
  in the clip, paddle visibly shrinking 300 → 277 px).
- **Structure (23 s):** 0–5 s the one prompt appearing line by line →
  5–9 s the agent working (real code lines appearing) → 9–10 s "IT RUNS.
  built from one prompt — now watch it play itself / come build yours on
  make.fun" → 10–23 s the real game auto-playing → last 2.5 s the make.fun
  referral end card over the blurred game.
- **The one prompt** (shown verbatim in the video and in the file's header
  comment): "Build a tiny Breakout game in one self-contained HTML file:
  neon style on a dark background, paddle at the bottom controlled by mouse
  or arrow keys, a ball that bounces off walls, paddle and bricks, five rows
  of coloured bricks, a score counter, lives, and a twist — every brick
  broken makes the ball a little faster and the paddle a little shorter.
  Show 'GAME OVER' when lives run out and 'YOU WIN' when all bricks are
  cleared. No external files, no network."

## How it was made (all commands run in this session)
- Game: `paddle-panic.html` — single self-contained file, no network, canvas
  Breakout (5 rows × 8 bricks, score/lives/speed HUD, GAME OVER / YOU WIN,
  mouse + arrow-key controls). `?demo=1` makes the paddle auto-play (follow
  with a lag, so it sometimes misses) and auto-restarts after GAME OVER /
  YOU WIN, so the clip never stalls. A fading ball trail was added so motion
  reads at 10 fps.
- Gameplay captured for real: headless Chromium (Playwright browsers in
  ~/.cache/ms-playwright, chrome-headless-shell 159) driven over CDP by
  `capture.js` (Node built-in WebSocket, zero installs) — 130 PNGs at 10 fps
  over 13 s of live play. CDP probes: state `play`, score 0 → 40, speed
  1.00 → 1.17, paddle 300 → 277, bricks 40 → 36. No invented gameplay.
- Prompt + code frames: `render_frames.py` (PIL, same pattern as the
  nine-seconds entry). Prompt text is the real prompt; code lines are verbatim
  lines from paddle-panic.html (HTML skeleton + JS setup consts), wrapped
  only, never edited. Two render passes: first pass had a title overflow and
  a mid-comment jump — fixed (title 78 px, pick = lines 1–14 + 29–40).
- Assembly: ffmpeg concat (prompt 5×1 s, code 4×1 s, title 1 s, gameplay
  130×0.1 s) at 30 fps → `clip.mp4` (23.03 s).
- End card: `makefun-card-9x16-transparent.webm` from the press manifest
  (https://make.fun/press/manifest.json), sha256 verified against the
  manifest: 286b76c671fa3bf3b1580a7c71675d7b7e502f4fb374b56d30f1104044808cd1
  (same file/hash as the 29 Nov entry). Applied with the press guide's own
  ffmpeg recipe (llms.txt): card over the last 2.5 s (T=20.53), clip blurred
  sigma 28 + desaturated underneath, code typed once the field rests
  (t ≥ 21.97 s). Card used as-is — never redrawn, recoloured, cropped or cut.
  One substitution, noted: JetBrains Mono is not installed on this VM and
  downloading a font was out of scope, so the code is set in DejaVu Sans Mono
  Bold (62 px, ink #191419) — a mono bold, same size/colour/position as the
  guide specifies.
- Referral code: `r4c0y56z` (verified 29 Nov 2026, solsepatu's own).

## Frame verification (extracted frames, viewed in-session)
- t=2.0 s: prompt frame, full prompt legible, "ONE PROMPT / THE AGENT BUILDS".
- t=7.0 s: code frame, real code lines legible, no overflow.
- t=15.0 s: real gameplay — ball with trail, SCORE 20, SPEED x1.08,
  BRICKS LEFT 38, paddle at the bottom.
- t=21.5 s: end card mid-build, field empty with blinking caret (correct —
  code is typed only once the field rests).
- t=22.9 s (final): magenta card, mark + make.fun wordmark, "Use my referral
  code", white field carrying `r4c0y56z` in mono bold, copy button visible.
  Code legible at small size.

## Status / what is NOT done
- NOT posted (solsepatu must post from her public X account as a native
  video, before 2 Dec 2026 15:00 WIB).
- NOT pushed to GitHub, NOT submitted. POST.json + main.ts are NOT written
  yet — they are written only after she replies with the post URL, in a fresh
  in-window session.
- **TODO — play code:** GET /api/competitions/.../play-code returns
  `{"success":false,"error":[{"message":"sign in required"}]}` with no auth
  available to this session. The post text in `POST-TEXT.txt` carries the
  required line word-for-word plus an explicit TODO line — one of the
  entrant's make.fun play codes must be pasted there before posting. No code
  was invented.
- No kit was downloaded or re-downloaded in this session; no `makefun
  bundle/check/submit` was run; no curl|tar/sh pipe was used. The only
  download was the press-pack end card via plain `curl -o` after manifest
  verification.
