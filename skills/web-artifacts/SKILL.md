---
name: web-artifacts
description: Build small self-contained web tools, calculators, demos and interactive pages. Use when one HTML file should do a real job.
---

# Web artifacts

A calculator, a demo, a tiny tool. One file, opens anywhere,
does the job.

## Rules

- Self-contained by default: inline styles and script, no
  build step, no account, works offline after load. A CDN
  dependency is a decision, name it and pin it.
- The tool is the hero. Inputs up top, result impossible to
  miss, no landing-page fluff around a calculator.
- Real math, checked. Test edge inputs: zero, negative, huge,
  empty. Show units and rounding honestly.
- State survives a reload when it should: URL parameters or
  local storage, with a clear reset.
- Phone first. Big touch targets, readable type, no hover-only
  controls.
- No tracking, no surprise network calls. If it sends data
  anywhere, say so on the page.

## Process

Ask what decision the tool helps make. Build the smallest
version that makes it well, render it, click through it at
phone width, fix what breaks, then hand over the file.
