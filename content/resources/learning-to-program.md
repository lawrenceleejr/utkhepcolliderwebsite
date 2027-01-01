---
title: "Learning to program"
summary: "Courses and references for Python, C++, Linux, git, and bash."
weight: 10
showTableOfContents: true
---
## Online courses

[HEP Software Training curriculum](https://hepsoftwarefoundation.org/training/curriculum.html): An introduction to the software skills that newcomers to high energy physics need: the Unix shell, Python, C++, and good habits for writing code. It is made of separate modules, so you can focus on what matters to you.

[Learning Basic Programming](https://www.linkedin.com/learning/collections/6702104488657858561?u=42574436) on LinkedIn Learning: Short courses chosen by Dr. Holmes for students new to particle physics. They cover basic Linux, C++, Python, git, Vim, and Sublime Text. UTK gives you access.

[edX Computer Science](https://www.edx.org/learn/computer-science): Free, self-paced courses in a format similar to college classes. If you're not sure what to pick, [CS50x](https://www.edx.org/course/cs50s-introduction-to-computer-science) starts from very low-level concepts and moves on to high-level languages. You may be asked to buy a certificate, but you don't need one to take a class.

[MIT OpenCourseWare](https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/): Archived MIT courses, some with video lectures, assignments, and solutions. [EECS 6.00](https://ocw.mit.edu/courses/electrical-engineering-and-computer-science/6-00sc-introduction-to-computer-science-and-programming-spring-2011/) is a good place to start, though the lectures are a bit dry. Courses with "SC" in their number have recorded lectures, assignments, solutions, and exams.

[Real Python](https://realpython.com/learning-paths/): One of the best resources for Python, organized into learning paths. Anything labeled "tutorial" is free. Anything labeled "course" is mostly paid.

[Corey Shafer's YouTube channel](https://www.youtube.com/c/Coreyms/playlists): Excellent tutorials on Python, git, development environments, terminal commands, and SQL.

## Bash scripting

The best guide is [Greg Wooledge's wiki](http://mywiki.wooledge.org/), "the most complete and the most pedantically correct resource on bash programming on the internet," according to [this Reddit comment](https://www.reddit.com/r/linux_programming/comments/9suqzb/new_here_what_is_the_best_available_resource_to/e8t92p2/). It suggests this order:

1. Read [the practices page](http://mywiki.wooledge.org/BashGuide/Practices), then [the rest of the guide](http://mywiki.wooledge.org/BashGuide).
2. Write some scripts and get some experience.
3. Read [the FAQ](https://mywiki.wooledge.org/BashFAQ) and [the pitfalls](https://mywiki.wooledge.org/BashPitfalls).

Other references:

- The [Bash Hackers wiki](https://bash-hackers.gabe565.com/) (a mirror; the original has shut down) is lighter and often easier to follow.
- The [official manual](https://www.gnu.org/software/bash/manual/html_node/index.html) is complete but terse.
- Tutorials for [sed](http://www.grymoire.com/Unix/sed.html) and [awk](http://www.grymoire.com/Unix/Awk.html), which you will meet sooner or later.
- Best practices: [shell scripting best practices](http://fahdshariff.blogspot.com/2013/10/shell-scripting-best-practices.html), [common mistakes](http://www.pixelbeat.org/programming/shell_script_mistakes.html), [strict mode](http://redsymbol.net/articles/unofficial-bash-strict-mode/), and [robust scripts](https://www.davidpashley.com/articles/writing-robust-shell-scripts/). Not everyone agrees about `set -e`; [here is why](https://mywiki.wooledge.org/BashFAQ/105).

Bash is a glue language: use it to connect other tools. If you start to need arithmetic, it's time for a real programming language.

## Other helpful resources

- [ACCESS](https://access-ci.org/), the NSF's network of computing resources and the successor to XSEDE, offers training in high performance computing.
- [CMS code style guide](http://cms-sw.github.io/cms_coding_rules.html): a must-read if you plan to submit code to a CMS repository. Individual projects may have more requirements.
- [Natural units conversion guide](https://github.com/ymzhong/naturalunit)
