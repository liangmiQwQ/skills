---
name: code-quality
description: Load this skill when you are modifying a project's code.
---

Load $modifying-system before you change an existing system, including adding a new feature to existing code. Load $handling-diagnostics when you meet tricky lint errors.

After you finish your task, also run a round of simplify according to $modifying-system before commit or summarizing.

# Code Quality

The most important rule of my code style is always to find the regular patterns emerging from irregular logic. You can change the way you organize the code, and use comment to achieve this goal.

## Organize

One goal to achieve when coding is to make the code more structured and predictable. That will make humans easy to control and review your code.

For example, you can use a big `match`(Rust), and handle different branches for different cases with simple lines.

A thousand lines of structured, predictable, regular code is better than five hundred lines of messy code.

## Comments

**Comments are necessary for complex logic.** Do not wrap a sentence's comment into multiple lines unless the linter / checker requires.

We should keep comments simple and short. If the next reader can infer it from the code in three seconds, the comment is unnecessary.

Keep comments that capture what the code cannot express on its own:

- A non-obvious constraint or external requirement
- Why a seemingly better approach was rejected
- Context that only exists outside the codebase (a spec, a quirk of an upstream service, a compliance rule)

And the comments there should explain why, not what.

Never write a doc comment that only restates the function name — it adds nothing and will drift out of sync.

---

Another acceptable form of annotation is a flow comment for complex functions. For a part of complex, multiple phases logic, we can add comments like `// 1. Check environment` `// 2. Read config` to help human divide code into different parts.

If a piece of logic can be clearly divided into multiple stages and exceeds 50 lines, then it needs flow comments.

---

After finishing your whole implementation, check the code diff, if the diff is more than 50 lines while there are no comments added, there are problems.

## Visibility

**Start with nothing visible. Add visibility only when another module needs it.**

Every export or public item is a contract: a name that must stay stable, a surface that must stay compatible. Keep that surface as small as possible.

## After writing

After finishing the goal, you need to review your own code. Especially focus on the code organization.
