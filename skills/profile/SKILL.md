---
name: profile
description: Review and rewrite an employee's LinkedIn profile, including headline, About, experience and skills, from pasted text, a resume or a PDF. Use for LinkedIn profile, headline or About improvements. 优化领英个人档案。
argument-hint: "[pasted profile, or resume/PDF path]"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` and the context files it names. Request: $ARGUMENTS

1. Work from pasted text or a file. With only a profile URL, ask for the text or for the PDF from the
   user's own profile page; do not scrape it.
2. Establish the goal: credibility in the current role, hiring, customers, or a new job. If a job
   search might be private, warn that visible edits and "Open to work" can be noticed by colleagues.
3. Name the three changes that matter most, then rewrite only the sections supplied:
   - Headline, up to 220 characters: what they do, for whom, in searchable words.
   - About, up to 2,600 characters: first person, strongest point first, evidence, how to reach them.
   - Experience: scope, action, result. Missing numbers become `[ADD: ...]`, never estimates.
   - Skills: only those the source supports.
4. Check with `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_text.py" headline <file>` and `about <file>`.
5. Return each section in its own code block, followed by facts to verify.
