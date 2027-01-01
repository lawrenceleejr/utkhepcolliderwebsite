---
title: "Full Name won the Name of Prize"
date: {{ .Date | time.Format "2006-01-02" }}
# Names exactly as in data/people.yaml. Their portraits appear with the story.
people: ["Full Name"]
# One line per prize, for the honor roll. Delete if there is none.
honors:
  - {who: "Full Name", prize: "Name of Prize"}
# true: show among the five top stories on the home page (newest first)
feature: true
# Uncomment to give it the large spot until a newer story is marked lead
# lead: true
# Optional photo in assets/img/ to use instead of portraits:
# image: "img/my-photo.jpg"
# image_alt: "What the photo shows"
sources:
  - {name: "Read more at UT Physics", url: "https://physics.utk.edu/"}
draft: true
---
One short, casual sentence with a real fact in it: a number, a place, or what the work is about.
