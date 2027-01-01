---
name: shadcn-ui
description: Build interfaces with shadcn/ui components, themed to the product instead of the defaults. Use in React projects that use or want shadcn.
---

# shadcn/ui

The components are yours once copied in. Theme them like it.

## Rules

- Check what the project already has before adding: Tailwind
  version, component folder, existing theme tokens. Match the
  house setup, do not start a second one.
- Add components one need at a time. A folder of forty unused
  components is dead code with good branding.
- Theme through the full semantic token set the installed
  components use: background, foreground, card, popover,
  primary, secondary, muted, accent, destructive, border,
  input, ring and radius, in both modes. One accent, real contrast, dark mode
  checked, not assumed.
- The default look is a starting point, not the design. Pair
  with ui-ux-design direction so the product does not look
  like every other dashboard.
- Keep accessibility the components give you: labels, focus
  rings, keyboard paths. Restyling must not strip them.
- Edit copied components when the product needs it, and note
  why in a comment. Future updates then merge with eyes open.

## Process

Install through the official CLI at a pinned version, add the
components the page needs, theme, then render and look at it
on phone width before calling it done.
