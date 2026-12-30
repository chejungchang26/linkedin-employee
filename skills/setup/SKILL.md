---
name: setup
description: Set up or update the user's LinkedIn voice profile and company social media policy for the linkedin-employee plugin. Use when the user wants to configure the plugin, change their tone, or add company rules. 设置 LinkedIn 语气与公司政策。
argument-hint: "[voice | policy]"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first. Request: $ARGUMENTS

1. Read any existing files in `~/.claude/linkedin-employee/`. Update them; keep what the user did not change.
2. Ask in one message, skipping what is already known:
   - Role, field, and company (company is optional).
   - Goal: reputation, hiring, sales, or sharing knowledge. Who should read it?
   - Two or three topics they can speak about first-hand.
   - Two or three things they wrote and like. Any words or styles they dislike?
   - Their company's social media policy, pasted or as a file path. Who approves sensitive posts?
3. Write `voice.md`: role, goal, audience, topics, languages, and tone as concrete habits seen in the
   samples (sentence length, humor, emoji use, openings), with the samples kept verbatim.
4. Write `policy.md`: only rules the user supplied, under Banned, Needs approval, Required disclosure,
   Approver. Keep the policy's own wording. If there is no policy, do not create the file or invent rules.
5. Show what was saved and where. Never store passwords, cookies or tokens.
