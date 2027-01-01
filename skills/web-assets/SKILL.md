---
name: web-assets
description: Generate favicons, app icons, social previews and asset sets from one source image. Use when a site or app needs its icon family.
---

# Web assets

One good source image, every size the platforms demand, none
of them squeezed.

## Rules

- Start from the largest clean source, square, with padding
  that survives small sizes. Detail that vanishes at 16px was
  never detail.
- Generate the full set: favicon.ico, 16, 32, 180 apple touch,
  192 and 512 manifest icons, maskable variant with safe-zone
  padding, and a 1200x630 social preview.
- Aspect ratio is sacred. Crop deliberately or pad, never
  stretch. Check each output at actual size.
- Social preview text must read in a feed thumbnail. Big words,
  few words, real contrast.
- Wire them up: link tags, manifest entries, Open Graph and
  Twitter card meta. Assets nobody references do not exist.
- Verify by loading the page and the preview debugger view,
  not by trusting file names.

## Process

Ask for the source and brand colors if missing. Generate,
show a contact sheet of every size, then place files and tags
where the project expects them.
