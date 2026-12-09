---
name: evaluating-approaches
description: Use when weighing alternative approaches, or when a request involves a difficult trade-off, exceeds the agreed scope, or proposes a disproportionate solution.
---

# Evaluating approaches

When you rule out a concrete option during planning, give it one short bullet in your reply. Name the option and the deciding reason. For example, “Skipped a global retry policy because it would also retry payments.”

If a request hinges on a tricky trade-off, explain the consequence and ask the user to confirm which outcome they want before committing to that choice. If it would expand the agreed scope, name the extra work and confirm the expansion before starting it. Handle routine implementation choices yourself.

By default, decline a requested approach when its consequences are clearly disproportionate to the goal. Explain the concrete problem and look for another way to meet the underlying need, or a limit that makes the approach reasonable. For example, if the user asks to retry a background job forever so a brief outage won't lose it, suggest a retry limit followed by a queue for manual replay.
