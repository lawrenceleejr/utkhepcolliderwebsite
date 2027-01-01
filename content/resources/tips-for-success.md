---
title: "Tips for success"
summary: "Advice from the faculty on email, meetings, notes, talks, and computing."
weight: 30
showTableOfContents: true
---
Not everyone shares all of these opinions, so the faculty who endorse a tip have signed it with their initials: TH for Tova Holmes, LL for Lawrence Lee. Some we just haven't gotten around to endorsing yet.

## Organize your life

### Get good at email

- You will get *tons* of email on CMS, and you'll need a system for managing it. Spend some time setting up filters so that you always see the important things and can periodically clear out the routine ones. Most people expect an answer to a work email within 24 hours. [TH, LL]
- Learn the keyboard shortcuts for your email app. You will be dealing with hundreds of emails, so it's best if this is efficient! [LL]
- Apps like Gmail and Spark can snooze an email until tomorrow, next week, or the day of the meeting. That clears it out of your inbox (and therefore attention, and therefore stress) until you need to deal with it. [LL]
- Be communicative. Confirm meeting times, and don't leave threads open-ended and assume there's an agreement. [TH, LL]
- There is lots more in this [LinkedIn Learning course](https://www.linkedin.com/learning/productivity-tips-taking-control-of-email). [LL]

### Use a to-do list

Your brain is a terrible place to store information! You'll forget things, and you'll stress yourself out trying to remember them. A to-do list app (or literal paper) is very good at this. Some of us use [Todoist](http://todoist.com/), which is pretty nice and free. Watch [this video on "Getting Things Done"](https://www.linkedin.com/learning/getting-things-done/benefits-of-getting-things-done?contextUrn=urn%3Ali%3AlearningCollection%3A6705099764628885504&u=42574436) for tips on getting started. [TH, LL]

### Know when you're doing what

- Use a calendar app. You can export Indico events into it, and even subscribe to an event category so it fills in automatically. [TH, LL]
- On an Indico category, click "Export to scheduling tool" and subscribe to the second link in your calendar app. Your calendar will update itself with the meetings you care about, even those with agendas that need a login. [TH, LL]
- If you still miss meetings, add automatic alerts right before they start. If you need uninterrupted time to work, schedule it in your calendar. [TH, LL]
- In the Mac's built-in calendar, turn on time zone support in the advanced settings, and never miss a meeting because of time zones (or DST!) again. [TH, LL]

### Pay attention in meetings

Figure out what makes you a good listener. For me it's taking notes as I go along and closing chat clients. Close distracting windows, and try not to browse or work during a meeting. If you're there in person, try closing the laptop and taking notes on paper. [TH, LL]

### Make sure you're always learning

- Never pretend to know things you don't, and ask questions when you don't understand something. If you're in a large meeting where you don't feel comfortable speaking up, message someone privately, or write the question down for your next chat with your supervisors. If you're doing a task that doesn't involve learning anything new, talk to your supervisor about changing that. [TH, LL]
- Learn to take each question to the right audience: professors, postdocs, fellow students, or the right email list, Slack, or Mattermost. [TH, LL]
- Sitting in the shared office is a great way to learn from your peers and to bounce day-to-day ideas off of them. [TH, LL]

### Automate, automate, automate

Don't waste time on things you no longer learn from. Write scripts that can scale, so you don't have to rewrite the same code over and over. Use cron jobs for anything periodic. Let computing reduce your stress and free up some of your attention. [TH, LL]

### Get good at giving talks

- HEP has huge collaborations, so a huge part of our work is communicating with colleagues.
- Read this [list of suggestions](https://www.elsevier.com/connect/how-to-give-a-dynamic-scientific-presentation) for scientific presentations. Notice what other people do well in talks, and emulate it.
- Some people don't like practice talks, but they're necessary! Schedule them, send your slides to your supervisors beforehand, and get feedback before you give the actual talk.
- Generally err on the side of more background material.
- Think twice before putting more than two plots on a slide. Or even one. [TH, LL]

### Take useful notes

Use Evernote, Apple Notes, Simplenote, Bear, a personal TWiki, whatever you want. But keep one organized, central, searchable place for notes, code snippets, small results, and plots. Think of it as your lab notebook, and as your outboard memory. [TH, LL]

## CMS tips

### Know who to ask

Figure out what's a good question for a postdoc, a professor, or a fellow student. Learn which Slacks and Mattermosts reach a broader audience. Use the CMS mailing lists for analysis help and distributed computing help.

### Take advantage of the community

See what's coming up at the [LPC](https://lpc.fnal.gov/), including its [schools and workshops](https://lpc.fnal.gov/programs/schools-workshops/index.shtml). Watch the [CERN Summer Student Lectures](https://cds.cern.ch/search?cc=Summer+Student+Lectures&ln=en&rg=50).

### Attend the CMS General meeting

You'll get an [overview](https://indico.cern.ch/category/677/) of what's going on in the experiment each week, and learn the context of your own work.

## Computing tips

- **Back up your work.** Make sure that if your laptop falls into the river tomorrow, you don't lose anything. Use Dropbox or CERNBox. Put all code in a GitHub or GitLab repository. Write notes in something cloud-synced and papers in Overleaf or a remote git repository. [TH, LL]
- **Use Python for any computing task you find yourself repeating.** DRY (don't repeat yourself) applies to writing functions and classes, but also to every other part of your life. [TH, LL]
- **Get comfortable with git.** This is one of the most important things you can do. Know what a branch is and how repositories relate to each other. Take a course, then practice until it's muscle memory. Once you're comfortable, [hearing Linus Torvalds talk about git](https://www.youtube.com/watch?v=4XpnKHJAok8) is very enlightening. [TH, LL]
- **Get a good, reliable microphone setup**, especially if you're not on a Mac. Test it with a friend. It's a bad look to be the person in the meeting with distorted sound. [LL]
- **On a Mac, install [Homebrew](https://brew.sh).** It is your friend.
- **Look into [Miniconda](https://docs.conda.io/en/latest/).** It's a little opaque at first, but it's the easiest way to get ROOT and Python to play nicely, and to keep your software environment separate from your computer. Then try micromamba, which is waaaay faster. [TH, LL]
- **Pick a text editor and get good at it.** You're not allowed to use nano, gedit, or anything like that. Emacs, Vim, Sublime Text, and VS Code are all incredibly powerful. Learn Emacs or Vim, since we do a lot of work on remote machines, and know the basics of both in case you're stuck with the other one. Learn bulk and rectangular edits. (LL uses Sublime and Emacs, sometimes VS Code. TH uses Vim, and sometimes Sublime.) [LL]
- **Use [LinkedIn Learning](https://oit.utk.edu/training/online-training/lil/)**, which UTK gives us for free. It covers everything from photography to machine learning, and is great for computing foundations: Linux, bash, git, and Python. Start with [Larry's Starter Kit for HEP](https://www.linkedin.com/learning/collections/6702106055167504384). [TH, LL]
- **Get as comfortable with regular expressions as you can.** None of us is fully comfortable with them. [regex101.com](https://regex101.com) is one of the only ways to feel like it might one day be possible.
- **Personal workstations:** Windows < Windows with WSL2 << Linux << Mac. [TH, LL]
