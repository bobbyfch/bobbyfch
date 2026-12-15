# Profile artwork

- `profile-motion.gif`: one-pass, 4.62 s motion contact sheet, with a still fallback. No external image service.
- `sirna-motion.gif`: comparison of the two original sample-document captures in `side-a-sirna.webp`.
- `arcade-play.webp`: crop from a live Bob’s Adventure gameplay capture (15 Dec 2026).
- `limaraya-mark.webp`: official public [Limaraya wordmark](https://limaraya.com/brand/wordmark-ink.svg) on an opaque background.

Optional regeneration: run `python assets/generate-motion.py` with Pillow and Manrope/DM Sans fonts; set `PROFILE_FONT_DIR` if needed. The README requires no build or runtime dependencies.
