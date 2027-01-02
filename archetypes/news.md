---
title: "Full Name won the Name of Prize"
date: {{ .Date | time.Format "2006-01-02" }}
# Names exactly as in data/people.yaml. Their portraits appear with the story.
people: ["Full Name"]
# One line per prize, for the honor roll. Delete if there is none.
# Add `year: 2027` if the award is for a different year than the story date.
honors:
  - {who: "Full Name", prize: "Name of Prize"}
# true: show among the five top stories on the home page (newest first)
feature: true
# Uncomment to give it the large spot until a newer story is marked lead
# lead: true
# Optional photo in assets/img/ to use instead of portraits:
# image: "img/my-photo.jpg"
# image_alt: "What the photo shows"
# For a paper, a representative plot from its arXiv page, saved in assets/img/papers/:
# plot:
#   src: "img/papers/my-plot.png"
#   arxiv: "2607.09621"
#   figure: "Figure 3"
#   license: "CC BY 4.0"
#   alt: "What the plot looks like"
#   caption: "What the plot shows, in plain words."
#   keep_portraits: true   # only if the News list should still show faces
sources:
  - {name: "Read more at UT Physics", url: "https://physics.utk.edu/"}
draft: true
---
One short, casual sentence with a real fact in it: a number, a place, or what the work is about.
