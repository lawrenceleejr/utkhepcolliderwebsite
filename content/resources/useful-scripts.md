---
title: "Useful scripts"
summary: "Code examples to start from when you take on a new task."
weight: 80
---
If you're trying something new, there might be a useful starting point here.

**[basic2DGridDataInterpolation.py](https://gist.github.com/lawrenceleejr/fe2f9f65df73a447f76893662c77edc1).** Takes three sets of numbers that give the x, y, and z values of a set of points, and shows them in the xy plane with z as color. Values between the points are interpolated with SciPy's `griddata`. It works like a Pythonic `TGraph2D`, with more flexibility in the interpolation and drawing.
