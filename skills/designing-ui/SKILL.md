---
name: designing-ui
description: As long as you are doing UI / style-related work, including in-app tip texts, you should load this skill
---

## Design Principles

### 1. Icons Are the Text

Use icons boldly — they are the most expressive way to communicate button and UI purpose at a glance.

- Prefer **icon + text** compositions over text alone
- In compact or icon-heavy UIs, icons can fully replace text labels
- Choose icons that semantically match the action, not just aesthetically

### 2. Stick to the Theme Color

Reuse the theme color already established in the project. Do not introduce new colors arbitrarily.

- Most projects use black / white and a gray-family palette: `slate`, `gray`, `zinc`, `neutral`, `stone`, `taupe`
- For greenfield projects, default to **slate** or **stone**
- Reserve colorful, bright accents for the **index / hero section** — not the everyday working UI the user stares at for hours

### 3. Use Opacity Instead of Hardcoded Colors

Prefer opacity-based color expressions over hardcoded hex/rgb values.

- `bg-black/10` reads more clearly than `bg-[#1a1a1a]`
- Interactive states (hover, focus, active) should use **opacity shifts or subtle translation**, not color swaps
- This keeps the palette coherent and reduces the number of color tokens

### 4. Flat UI with Borders Only

Default to a flat, border-defined layout. Avoid decorative depth unless explicitly requested.

- No heavy box shadows
- No gradient backgrounds on components
- No background animations on interactive elements
- Borders (`border`, `divide-*`, `ring`) are the primary structural tool

### 5. Typography: Load the Right Font for the Context

- For **hero / landing sections**: load an expressive or display font freely — don't default to system fonts
- For **application UI**: prefer a clean **sans-serif** that fits the project, not the default Inter look
- Avoid mixing more than two font families in one view

### 6. Keep Tip Texts Short

Tips are the short helper texts under headings, fields, and buttons, or on empty pages. If a tip takes up more than about **1.8 lines** on screen, shorten it.

- Cut what everybody already knows, and what the title, label, or button next to it already says
- Keep the **why** that users would not guess, and any effect that would surprise them
- If the detail still matters, move it to the docs and link to it
- Leave confirm dialogs, errors, landing copy, and CLI help alone. This rule is only for tips

For example, under a "Committer email" field, cut "Commits use this email". Keep "The noreply address keeps your email private".
