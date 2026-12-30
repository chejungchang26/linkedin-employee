---
name: maintain
description: Keep the user's LinkedIn presence going with a regular check-in that reviews drafts waiting for approval, proposes the next post, comments and profile updates, and prepares approved posts for the user to publish. Use for LinkedIn maintenance, a weekly LinkedIn routine, the draft queue, or publishing an approved draft. 维护领英、每周例行、待批准草稿、发布。
argument-hint: "[weekly | queue | publish <draft>]"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` and the context files it names. Request: $ARGUMENTS

The user makes every publishing decision. Drafts wait in `~/.claude/linkedin-employee/drafts/`, one
plain-text file per post named `YYYY-MM-DD-topic.txt`, holding only the text to publish. Posts published
with the script move to `published/`. These folders are the record: do not guess what is live.

## Weekly check-in (default)
1. List waiting drafts and recent published posts. Mention drafts that are stale or no longer true.
2. Ask what happened this week that they can discuss publicly. Do not fill the gap with invented news.
3. Propose, in one short list: one post; up to three comments, on posts the user pastes; and one profile
   update, only if something changed. Skipping a week is fine.
4. Draft what they choose by following `${CLAUDE_PLUGIN_ROOT}/skills/post/SKILL.md`, review it against
   `${CLAUDE_PLUGIN_ROOT}/skills/check/SKILL.md`, and save it to `drafts/`.
5. End with a table: item, status (Needs your approval, Needs company approval, Not ready), next step.

## Publish
1. Show the exact final text and the check verdict. "Looks good" about an idea or an earlier version is
   not approval of this text. If it changes, show it again.
2. After the user approves it, save it to `drafts/` and give them this command to run in their own
   terminal, with real absolute paths filled in: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/publish.py" "<draft>"`.
   First-time setup is in `${CLAUDE_PLUGIN_ROOT}/references/publishing.md`; walk them through it once.
   The plugin and the draft must be on the computer they run it on, which a cloud session is not.
   Pasting into LinkedIn is the fallback. If they confirm a pasted post is live, move the draft to `published/`.
3. Never run `publish.py`, work around its prompts, or ask for or accept the access token.

Comments, messages and profile edits are always pasted by the user.
