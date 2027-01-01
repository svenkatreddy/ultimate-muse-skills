---
name: threejs-web
description: Build interactive 3D scenes for the web with Three.js. Use for product viewers, 3D explainers and WebGL or WebGPU pages.
---

# Three.js for the web

3D on a page earns its weight only when turning, zooming or
moving through the thing teaches something a picture cannot.

## Rules

- Pin the Three.js version exact. The API moves, examples rot.
- Budget first: polygon count, texture size, frame rate on a
  mid phone, not a desktop GPU. Compress textures, reuse
  geometry. Removing an object frees nothing: dispose its
geometry, materials and textures explicitly.
- Lighting makes or breaks it. One key light, soft fill, an
  environment map for reflections. Flat light, flat product.
- Controls with limits: orbit range, zoom range, damping.
  Free cameras get lost and users leave.
- Fallback is part of the design. No WebGL, slow device, or
  reduced motion gets a good static image and the same words.
- Load progressively. Show something true fast, refine after.
  A spinner over a black canvas is a bounce.

## Process

Prototype the scene with primitives before real models. Check
frame rate with the stats on. Test on a phone-sized viewport
with touch, not just a resized desktop window.
