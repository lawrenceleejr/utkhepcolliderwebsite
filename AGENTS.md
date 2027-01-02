# Preferences for this site

Read this before changing the site, whether you are an AI agent or a person. It records what the group has asked for so far. `README.md` explains which file to edit for each kind of change, and the comment at the top of each file in `data/` explains its fields.

When someone asks for a lasting change in style, add it here.

## The point of the site

- News comes first, mostly about what students and postdocs do. Big prizes and achievements matter most.
- The site covers the Holmes, Lee, and Spanier programs.
- Call the group "High Energy Colliders", not just "high energy physics" or "CMS". UT has a separate heavy ion group.

## Voice

- Casual, light, and short.
- Avoid the usual [signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing):
  - no puffery, such as "groundbreaking", "prestigious", or "showcasing"
  - no lists of three just for rhythm
  - no em dashes
  - no "not just X, but Y"
  - no "-ing" phrase tacked on the end to say why something matters
- State the fact and stop. If it is impressive, readers will see that.

## News items

- One line each, written like a headline: a short fragment with no period at the end. Never a story, and never a page of its own.
- At most one link, to an outside page about it. Look for a department story at [physics.utk.edu](https://physics.utk.edu) first.
- Newest first, always.
- Every item is the same size. A big moment gets warmer words and some emojis, not a bigger box.
- Write "congrats", not "congratulations".
- Use numbers when they tell the story: "9 members attended, 3 plenaries, 2 parallel talks, 4 posters".
- For someone finishing a PhD, say they "defended their dissertation" (or his or her, if you know), with party emojis.
- When someone leaves, say where they went only if the group has said it is fine to share.
- Jokes are welcome when the physics invites them, as in "Higgs boson spookiness!"

Good examples:

> Larry named Cottrell Scholar
>
> USMCC2026 meeting co-chaired by Larry: 9 members attended, 3 plenaries, 2 parallel talks, 4 posters
>
> Huge congrats to Dr. Daniel Ally (Holmes Group), who defended his dissertation! 🎉🥳🎊

## Names

- In news items, Tova Holmes and Lawrence Lee are just "Tova" and "Larry". Everyone else gets a full name.
- On the People page and in the honors list, use full names: "Tova Holmes" and "Lawrence Lee".
- After a student's or postdoc's name in the news, say whose group they are in: (Lee Group), (Holmes Group), (Spanier Group), or (Holmes and Lee Groups). If several people share a group, say it once: "(both Lee Group)". If it is the whole group, just say "Lee Group".
- If you aren't sure whose group someone is in, ask. Don't guess.
- Mark people who had already left when they won something as alumni.
- Don't guess pronouns.
- JP is listed as "John (JP) Dervan" on the People page, and "JP Dervan" in the news.
- Tova's and Larry's Fermilab LPC positions are "Sr Distinguished Researchers". Don't drop the "Sr".

## Credit and accuracy

- Credit everyone who did the work, faculty included. If a student and an advisor both did it, name both.
- Say what each person's part was: organized, chaired, edited, co-led, spoke.
- Only say we organized an event if someone really helped run it. Giving a talk or judging posters doesn't count.
- List an honor under the year of the award, which can be later than the year it was announced.
- Leave out honors someone won before joining the group.
- Keep student, postdoc, and faculty honors in one list.
- If a date, name, or number can't be confirmed, ask or leave it out.

## Privacy

- This repository is public, and so is its history.
- No student email addresses. Faculty and postdoc emails are fine.
- No dollar amounts, no pending or declined applications, and nothing from internal messages or group records unless the group says it can be public.
- If someone asks to keep something off the site, leave it out, and don't record the detail here either.

## Pages

- **Research:** short paragraphs on one page, with no separate page for each topic. The MAIA 3D viewer is at the top of this page.
- **Outreach:** describe past projects in the past tense. Keep photos small, with no captions.
- **Resources:** keep the tips for success easy to find.
- **Home:** the big headline is "HEP Colliders and Accelerators at UTK". The group's name everywhere else is still "UTK High Energy Colliders". The short lists are titled "Recent honors" and "Our alumni went on to". The sponsor logos are titled "Support from".

## Pictures

- For a paper, use a representative plot from its arXiv page. Check the license first.
- For an event, show people doing something: talking at a poster, playing on stage, or the group photo.
- Don't let text cover a face.
- Credit photographers on the News page.

## Look and feel

- Dark, warm, and professional, with Tennessee orange as the accent. No plain gray or white backgrounds.
- A little depth: frosted glass over pictures or moving content, and backgrounds that drift and soften as you scroll, but do not follow the mouse. Keep the glass fairly clear, and don't put it over plain black, where it only looks gray.
- Animations are subtle and quick, and off for people who prefer reduced motion.
- Check everything on a phone. Photos and type should not look huge there, and the page must not scroll behind an open menu. iPhones show the page behind the clock, so anything fixed to the top of the screen has to run on past it.
- Charts and plots follow Edward Tufte: show the data, label it directly, and leave out decoration.
- Logo grids: center aligned, with even columns, labels on a shared line, and sizes balanced by eye. Use the wide version of the department's logo.

## Working on the site

- Commit and push before testing.
- Work on a branch. Open a pull request or merge to `main` only when asked, because `main` publishes to the live site.
- Before you call something done, build with `hugo --minify --panicOnWarning`, run `python3 scripts/check_links.py public`, and look at the page at phone and computer widths.
- Don't edit `themes/blowfish`. Override it in `layouts/` or `assets/`.
