# Artwork

- `cover-art.webp`: generated editorial still-life photography in Artistic Blue; a decorative study, not the official Limaraya mark.
- `profile-cover.gif`: 900 × 300 raster banner, a gentle 3.15-second single-pass photo movement. The type remains visible and stationary.
- `profile-cover.webp`: still version for reduced motion or direct viewing.

The GIF and still are generated from the same image with Pillow. The README requires no JavaScript, SVG, external badges, build, or runtime.

Regenerate using Cal Sans Display and DM Sans Regular (OFL font assets also available in the public [Raya Gallery](https://github.com/bobbyfch/raya-gallery) repository), with:

```sh
python assets/generate-motion.py --display-font /path/to/cal_sans_display.ttf --body-font /path/to/dm_sans_regular.ttf
```

Prior artwork and source captures remain recoverable in Git history.
