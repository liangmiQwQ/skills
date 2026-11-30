---
name: modifying-system
description: You are required to load this before modifying an existing system.
---

# Modifying System

First, decide which kind of change you are making. They follow different rules.

- **New feature on existing code:** don't implement it directly. Seek a universal structure first. See `Adding a New Feature` below.
- **Patch, bugfix, or TODO fill-in:** make a consistent, local, minimal change. See `Patch, Bugfix, or TODO` below.

A new feature is not "just the smallest local patch". The smallest local patch is exactly implementing it directly.

Either way, follow the maintainer's style, comments, and helper habits (`Consistent Change` and `Helper Style` below). Only the "keep it minimal and local" part is different.

For general organization, comments, and visibility, follow $code-quality. For tricky lint errors, load $handling-diagnostics.

## Adding a New Feature

When adding a new feature to an existing implementation, don't implement it directly. Instead, seek if there could be a universal structure instead.

A universal structure is one shape that holds this feature and the similar ones next to it, so the next one is just another entry, not another special case. Prefer that over a one-off bolt-on.

Before writing, ask:

- Is this feature one more case of something the code already does in a few places?
- Are there `if`s or flags scattered around that would become one `match`, one table, or one list if this feature joined them?
- Will the next similar feature need its own special handling again?

If yes, build (or extend) that structure, and put the new feature in as one regular case of it.

For example, a third `if kind == ...` check scattered across a function should probably become a `match` over `kind`, where each branch is a simple line.

Another example, if each existing subcommand is wired up by hand in two or three places (parse, dispatch, help text), don't wire a new one by hand again. Put them in one list, and add the new subcommand as one more entry.

If the feature really is a one-off and nothing similar exists, then don't invent an abstraction for it. But check first, do not skip this step.

## Patch, Bugfix, or TODO

### Consistent Change

When you are required to make a patch for a problem, you need to find the related part of the code.

It might be a function, a object or a class.

Before doing any change, you should quickly look through how the original maintainer organize the code, you can take a look at its code style, comment writing style and test style.

And when you modifying the code, you should also follow its code style and organize method. For example, if the original maintainer used a `for` loop to find a thing, you shouldn't modify it to other functions unless you have to do it. You aren't supposed to remove the original comments, unless they are outdated.

### Helper Style

Helper is not so helpful as you think for some cases.

We should follow the `consistent change` rule above. When you look through the original code style, you can take a look that whether the original code like to use helpers. If they prefer just inline code, you should also inline code. If they prefer put helpers in another file, each file contains only one helper, you should also follow it.

### Fill TODO

Sometimes, you are required to just finish a todo in codebase. This way, you should do changes like doing operation.

That means, you are not to supposed refactor the function's internal logic, or adjust its models, instead you should only care about the part marked as `TODO` (maybe a comment or a macro/function call). Focus on this and do not disturb other parts. Like this is a `TODO` in for loop, you shouldn't change this for loop to a while loop unless you have to do it.

If the `TODO` is actually a new feature, not a small fill-in, treat it as a new feature above.

## After writing

After finishing a change to an existing system, if you added a feature, check that you sought a universal structure first. If one belongs, the feature should land as a regular case of it, not as a one-off branch bolted onto the side.
