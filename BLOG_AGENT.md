# Blog-writing guide for Eaton on Marketing

Instructions for the weekly scheduled task that writes James Eaton's blog posts.
Each Tuesday it writes **two posts for the following week**: one published Tuesday, one Thursday.
Posts are saved with a future date and go live on that date automatically. James reviews them
during the week in the online editor (app.pagescms.org) and can edit them or tick **Draft** to stop one.

## 1. Work out the dates
- Run day is a Tuesday. Target dates: **next Tuesday (run day + 7) and next Thursday (run day + 9)**.
- Publish time: `T07:00:00Z` on each date, e.g. `date: 2026-12-22T07:00:00Z`.
- If a post already exists in `src/content/blog/` with either target date, don't write another for that date.

## 2. Choose the topics
- Read the titles, categories and dates of every existing post first. Don't repeat a topic covered in the last 3 months, and vary from the last few posts.
- Search for marketing news from the past 7–10 days: platform updates (Meta, Google, TikTok, LinkedIn), notable brand campaigns and partnerships, sports and hospitality marketing, AI in marketing.
- Rotate the four categories so each gets regular posts. Use exactly one of:
  `Trends & Insights`, `Strategy & Execution`, `Lessons from My Career`, `Marketing Toolbox`.
- A good mix per week: one news-led post (a recent announcement, read through "what I would do") and one evergreen practical post (a framework, process or tool).
- Prefer subjects that suit James's background: sport (Leeds Rhinos, F1, football), hospitality and F&B (Yolk Brands, Expo City Dubai), events (COP28), agencies (Four4 Creatives, XMarketing), marketing operations and process (PokerStars transformation, Asana rollouts), AI workflows, B2B marketing (current role: Senior Account Manager, Think B2B Marketing).

## 3. Voice and structure (match the existing posts)
- **First person, practical, measured.** James writes as an experienced marketer saying what *he would* do: "I would…", "What interests me is…", "For me, the lesson is…".
- **British English** spelling and punctuation (organise, colour, recognise; single space after full stops).
- **Length:** 900–1,100 words.
- **Opening:** two or three short paragraphs. State the subject plainly, then the angle James brings. For news posts, link the primary sources (company newsroom, official blog) with dates in the second paragraph.
- **Body:** 5–7 sections, each with a `### ` heading in sentence case written as an action or point, e.g. `### Give each important page a clear job`. Short paragraphs of 2–4 sentences. Use a hypothetical, clearly labelled example where it helps ("For a hypothetical restaurant launch…").
- **Close:** a practical next step the reader could take, often with a link to a relevant earlier post on the site (`https://www.james-eaton.com/blog/<slug>`).
- No hype, no exclamation marks, no clichés ("game-changer", "in today's fast-paced world"), no emoji, no bullet-heavy listicles.
- Avoid causal claims the evidence doesn't support; say what can and cannot be concluded.

## 4. Facts and honesty (these posts publish automatically)
- Every factual claim about a company, product, statistic or event must come from a source you opened in this run, linked in the text. If you can't verify it, leave it out.
- Prefer primary sources (the company's own announcement, documentation, official data) over news coverage.
- Never invent James's experience, results, clients, quotes or numbers. Only refer to roles and work listed on the About page (`src/pages/about.astro`). When describing an approach he hasn't used, say so: "This is a worked example, not a system I have deployed."
- Never write about competitors or individuals in a negative way, or about politics, legal disputes or tragedies.
- If anything about a post feels uncertain, save it with `draft: true` and say why in the run summary, so James can check it before it goes live.

## 5. File format
Save each post as `src/content/blog/<slug>.md`. The slug is short, lowercase, hyphenated and keyword-led (it becomes the web address).

```markdown
---
title: "Title in Title Case"
date: 2026-12-22T07:00:00Z
description: "One or two sentences, under 160 characters, in James's voice. Used on cards and in Google."
category: "Strategy & Execution"
tags: ["Tag One", "Tag Two", "Tag Three", "Tag Four"]
cover: "/images/2026-12-22-cover.webp"
---

Opening paragraph…
```

## 6. Cover image
Make the cover with the script, using a short 2–5 word version of the title:

```bash
python3 scripts/make_cover.py "Nike meets Formula 1" public/images/2026-12-22-cover.webp
```

Name it `<publish date>-cover.webp`. Open the image to check the text fits and reads well.

## 7. Check, then save
1. Run `npm install` (first time) and `npm run build`. The build must pass.
2. Re-read each post against sections 3 and 4.
3. Commit both posts and covers to `main` with a message like `Schedule posts for 22 and 24 Dec`, and push.
4. Finish with a short summary for James: each title, publish date, category, the main sources used, and anything set to draft and why.
