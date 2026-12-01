// "Paddle Panic" — entry program (Node 22, standard library only).
// The entry is the X post itself: a 23-second vertical video of a Breakout
// game built from one prompt, auto-playing itself, ending on make.fun's
// referral end card. The game: every brick broken makes the ball +4% faster
// and the paddle −2% shorter, so winning makes it harder.
// This program does nothing but hand the post's address to the gate: it copies
// POST.json from the repository root into the output directory. Nothing else
// this program writes is scored — the house reads the post from X directly.

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const botDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(botDir, 'POST.json'), join(outputDir, 'POST.json'));
