# forkstack

Use forkstack when the branches are pushed to a fork and the PRs go to its upstream repository.

## Set up forkstack

1. Check that `gh auth status` succeeds. If it doesn't, ask the user to run `gh auth login`.
2. Install the CLI if `forkstack` and `gh forkstack` are both missing: `gh extension install liangmiQwQ/gh-forkstack`, or `forkstack` npm package. Ask the user before installing. These two CLIs are essentially equivalent, so there is no need to install both.
3. The user must run `forkstack login` once and authorize the CLI in the browser. If a command fails asking for that, tell the user. You can't do it for them.

forkstack expects the fork as the `origin` remote, and the upstream repository as `upstream`, or the fork's parent on GitHub. Pass `--fork <remote>` and `--upstream <remote>` when the remotes have other names.

## How forkstack PRs look

A fork branch can't be the base of a PR in the upstream repository, so every PR in a forkstack stack targets the trunk directly, not the branch below it. As a result:

- GitHub's diff and commit list for a PR above the bottom also contain every PR below it.
- GitHub shows each PR as mergeable into the trunk on its own. It doesn't know about the stack, so the order comes from forkstack, not from the base branch.
- forkstack posts a comment on every PR in a stack, listing the whole stack in order. Its hidden `forkstack-agent` note lists each PR's branch.

## Build a stack

forkstack finds the stack from git history. Build each reviewable step on the branch below it.

```sh
git switch -c refactor-parser main
# commit the first step
git switch -c parser-plugins
# commit the second step
```

## Submit a stack

Check `forkstack submit --help` for `--dry-run` and `--body-file` before using them. Older versions may ignore unknown flags. Run `forkstack submit --dry-run` to check the remotes, branch order, existing PRs and stack link. Repeat `--exclude <branch>` to omit temporary branches. Keep the same flags when submitting, including `--draft` for draft PRs.

For each new PR, read its own diff and write a separate title and description. Use `--body-file -` with a quoted heredoc so the shell leaves Markdown intact. The branch marker goes on its own line, followed immediately by the title. Include only new PRs.

```sh
forkstack submit --body-file - <<'PR_TEXT'
<!-- forkstack: refactor-parser -->
refactor: split the parser into modules

Separate tokenization from parsing so plugins can extend either stage.

<!-- forkstack: parser-plugins -->
feat: load parser plugins

Let callers register a tokenizer for a custom file format.
PR_TEXT
```

You can also pass a Markdown file by path and check it with `forkstack submit --dry-run --body-file <path>`. Leave `--edit` to interactive users. Plain `forkstack submit` uses the first unique commit subject for each new title and leaves new descriptions empty.

## Update a stack

- Run `forkstack submit` to push updates to existing PRs. It preserves their titles and descriptions. If you added branches, supply descriptions for their new PRs with `--body-file`.
- You don't need `forkstack unstack` (or `gh forkstack unstack`) when a stack gains or loses PRs. Just run `forkstack submit`. It keeps the existing PRs and the stack's ID, and edits the comments on PRs that stay.
- After changing a lower branch, run `forkstack rebase` to replay each branch above it onto the new one, then `forkstack submit`. Don't `git merge` the lower branch into the one above: edits that exist only in that merge can be lost when the stack is flattened.
- After forkstack rebased the stack on GitHub, such as after a merge, run `forkstack sync` before changing anything. It pulls every branch, keeps local commits on top, pushes, and deletes merged branches.

## Commands

| Command                                          | Use                                                       |
| ------------------------------------------------ | --------------------------------------------------------- |
| `forkstack view`                                 | See the stack, with each PR's state, checks and review    |
| `forkstack submit`                               | Push the stack, open PRs, and link or update the stack    |
| `forkstack rebase`                               | Rebase the stack onto the latest trunk and force-push it  |
| `forkstack sync`                                 | Pull the stack from the fork, restack local commits, push |
| `forkstack checkout <pr-url \| number \| id>`    | Fetch a stack and check out its top branch                |
| `forkstack up`, `down`, `top`, `bottom`, `trunk` | Move between branches                                     |
| `forkstack unstack`                              | Unlink the stack, leaving its PRs open                    |

Don't run `forkstack switch`. It asks for a choice interactively, so use `up`, `down`, `top` or `bottom` instead.

## Conflicts during rebase

When `forkstack rebase` stops at a conflict, resolve the files, `git add` them, and run `forkstack rebase --continue`. Don't run `git rebase --continue` yourself. If the conflict isn't yours to settle, run `forkstack rebase --abort`, which restores every branch, and ask the user.

## Working on someone's stack

When reviewing a PR above the bottom, review only its own commits (`<branch below>..<this branch>`), and ignore the changes that belong to the PRs below it.

When merging, merge the bottom PR first, then wait for forkstack to rebase the rest onto the trunk before merging the next. Never merge a PR above an open one, or close one in the middle.

More at https://forkstack.dev/docs.
