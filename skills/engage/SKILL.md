---
name: engage
description: Draft LinkedIn comments, replies, connection notes and direct messages for an employee. Use when the user pastes a LinkedIn post, comment or message and wants a response, or wants to reach out to someone. 写领英评论、回复、私信、加好友附言。
argument-hint: "[pasted post or message, and your goal]"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` and the context files it names. Request: $ARGUMENTS

- **Comment**: add one thing: an experience, a useful counterpoint, or a specific question. One to four
  sentences. No "Great post!" and no summary of the post back to its author.
- **Reply**: answer what was actually said. For criticism of the employer, do not argue or speak for the
  company; suggest the approver or official channel, or not replying, when that is wiser.
- **Connection note**: a true reason for connecting, no pitch, at most 200 characters (some accounts
  allow 300). Check with `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_text.py" note <file>`.
- **Message**: why them, why now, one small request, easy to decline. Under 100 words.

Give two options that differ in approach, not just wording. Never claim to have read, used or met
something unless the user said so. Decline mass outreach templates posing as personal notes.
