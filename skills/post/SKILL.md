---
name: post
description: Draft or rewrite a LinkedIn post for an employee, or plan several posts, from an idea, notes, an article, a project or an event. Use for LinkedIn posts, work anniversaries, new roles, launches, hiring, event recaps and content calendars. 写领英帖子、内容计划。
argument-hint: "[idea, notes, file path, or 'plan 4 weeks']"
---
Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` and the context files it names. Request: $ARGUMENTS

## One post
1. Find the one point worth making and the first-hand detail that proves it. If there is no concrete
   detail, ask one question for it before drafting.
2. Draft in the user's voice:
   - The first two lines must stand alone, because the feed cuts the rest behind "see more".
   - One idea. Short paragraphs. Plain text: LinkedIn does not render Markdown.
   - Usually 80 to 250 words; the hard limit is 3,000 characters.
   - Zero to three specific hashtags. End with a real question only if the user wants the answer.
   - Avoid "thrilled to announce", "not X, but Y" constructions, one-word-per-line drama, stacked
     emoji, engagement bait, and lessons bolted on to the end.
3. Save the draft to a temporary file and run
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_text.py" post <file>`. Fix errors; weigh warnings.
4. Return the post in a code block, ready to paste, then two alternative openings, then anything to
   confirm or clear before publishing. Give one strong version unless asked for more. Offer to save it
   to the approval queue with `/linkedin-employee:maintain`.

## A plan
Return a table with date, topic, the user's first-hand angle, format, and what they must supply.
Default to one or two posts a week for four weeks. Build only on topics they can speak about, and
mark ideas needing approval. Do not promise reach. Offer to draft the first post.
