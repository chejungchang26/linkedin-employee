---
name: check
description: Check a LinkedIn draft before publishing for confidential information, company policy, missing disclosure, unsupported claims and length. Use when an employee asks whether something is safe or OK to post on LinkedIn. 发布前合规检查。
argument-hint: "[draft text or file path]"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` and the context files it names. Draft: $ARGUMENTS

1. Save pasted text to a temporary file and run
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_text.py" post <file>`.
   The script finds only mechanical problems; a clean result is not clearance.
2. Read the draft against `policy.md` and the default safeguards. Ask what a competitor, journalist,
   customer or colleague could learn from it, including from any image the user describes.
3. Start with one verdict: **Ready**, **Fix first**, or **Get approval**. Use Get approval whenever it is
   unclear whether information is public.
4. For each issue, quote the exact words, give the reason (cite the policy line if there is one), and
   suggest a fix. Then give a corrected version, unless approval must come first.
5. State what was not checked, such as unseen images or a missing company policy. This is not legal advice.
