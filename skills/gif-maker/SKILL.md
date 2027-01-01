---
name: gif-maker
description: Make small optimized GIFs for chat, docs and social posts. Use when a short looping clip beats a video file.
---

# GIF maker

A GIF is a joke with a file size limit. Small, sharp, loops
clean.

## Rules

- Short beats complete. Two to four seconds, one action, loop
  point hidden in the motion.
- Size budget first. Chat apps cap uploads, docs slow down.
  Aim under 2 MB, under 1 MB when it can.
- Shrink dimensions before crushing quality. 480px wide reads
  fine in chat. Crop to the action, cut dead frames.
- Palette matters. Fewer colors, dithering only when gradients
  band. Text needs contrast at final size.
- Frame rate 12 to 15 is plenty for most loops. 24 can grow the
  file a lot for smoothness nobody sees.
- Check the actual file: size, loop, first frame. The first frame is the common preview default, verify it
  on each platform it ships to.

## Process

Start from the cleanest source clip. Trim, crop, scale, then
optimize with ffmpeg palette generation in two passes. Report
the final size and dimensions with the file.
