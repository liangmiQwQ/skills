---
name: code-quality
description: Load this skill when you are modifying a project's code.
---

Load $modifying-system before you change an existing system, including adding a new feature to existing code. Load $handling-diagnostics when you meet tricky lint errors.

After you finish your task, also run a round of simplify according to $modifying-system before commit or summarizing.

# Code Quality

**Write for a junior developer.** Assume the next reader is a junior developer who is new to this codebase. Junior developers need simple code, not a lot of comments like an English exam. Make the code itself easy to follow, and only comment where the code cannot speak for itself.

Every rule below serves this one.

## Organize

Find the regular patterns emerging from irregular logic, and organize the code around them. Structured, predictable code lets a reader understand one case and then guess the rest.

For example, use a big `match` (Rust) and handle each case in its own branch with simple lines, instead of scattered `if`s and flags.

A thousand lines of structured, predictable, regular code is better than five hundred lines of clever, compact code. Don't compress logic to save lines.

## Simple Code

A junior developer should be able to read each line once and know what it does.

- **Flat control flow.** Return early for edge cases, so the main path is not nested three levels deep. Never nest ternaries.
- **Plain over clever.** If a long chain of combinators (`.map().filter().reduce()`, `.and_then().map_or()`) needs a second read, write a plain loop instead.
- **Names over explanations.** Pick a name that makes the comment unnecessary. Name magic values as constants. Don't abbreviate unless the abbreviation is more common than the word (`id`, `url`).
- **Types over flags.** Replace boolean parameters and stringly-typed states with an enum, so each case has a name and can be `match`ed.
- **One level of abstraction per function.** A function either coordinates steps or does one step, not both. But don't split code into tiny helpers that are called once; jumping between files is harder than reading ten more lines.
- **No defensive noise.** Don't add fallbacks, `try`/`catch`, or null checks for cases that cannot happen. Each one makes the reader wonder when it does happen. Handle real errors explicitly; never swallow them.

## Visibility

**Start with nothing visible. Add visibility only when another module needs it.**

Every export or public item is a contract: a name that must stay stable, a surface that must stay compatible. A small surface also tells the reader where to start.

## Comments

Comments explain what the code cannot: a non-obvious constraint, a rejected approach, or context outside the codebase. If a junior developer can infer it from the code in three seconds, don't comment it.

Keep each comment to one sentence on one line. Do not wrap it into multiple lines unless the linter / checker requires.

### Flow Comments

If a piece of logic can be clearly divided into multiple stages and exceeds 50 lines, add flow comments like `// 1. Check environment` `// 2. Read config` to divide it into parts.
