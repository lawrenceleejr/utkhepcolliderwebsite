---
title: "Full Name wins the Name of Prize"
date: {{ .Date | time.Format "2006-01-02" }}
# Names exactly as in data/people.yaml. Their portraits appear with the story.
people: ["Full Name"]
# One line per prize, for the honor roll. Delete if there is none.
honors:
  - {who: "Full Name", prize: "Name of Prize"}
# true: show on the home page with a large portrait (the newest five are shown)
feature: true
# Optional photo in assets/img/ to use instead of portraits:
# image: "img/my-photo.jpg"
# image_alt: "What the photo shows"
sources:
  - {name: "Read more at UT Physics", url: "https://physics.utk.edu/"}
draft: true
---
Two or three sentences: what the person won, what it's for, and what they work on.
