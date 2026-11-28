---
name: presenting-code
description: "Makes a slide deck that presents a code case, like a bug or a behaviour, as given, when, then steps with focused code. Gives no fixes. Use when the user asks to present code, make slides about code, walk an audience through a case, or invokes /presenting-code."
---
Make a slide deck that presents the case. The audience draws the conclusions.

## Output

Publish the deck as one hand-written HTML page with the Artifact tool, unless the user asks for another format. Do not use a Slides artifact type. It cannot do the code focus below.

Change slides with the arrow keys, space and a click. Show the slide number.

## Style

Use light mode only. Do not add a dark theme.

Make it neo-brutalist and minimal. Take inspiration from creativeapplications.net:

- A white or off-white background, black text and black rules of 2px or more.
- A monospace font for code and labels. One plain sans-serif font for the rest.
- A strict grid with large margins and a lot of empty space.
- Flat colour. One accent colour at most. No shadows, no gradients and no rounded corners.
- Large, short headings. Few words on each slide.

## Code

Highlight the code with Shiki. Load it from `https://cdn.jsdelivr.net/npm/shiki@3.2.1/+esm` and use a light theme.

Show the lines in focus at 100% opacity. Show the lines around them at 50% opacity.

Give the focus as line numbers on each slide. Do not add marker comments to the code.

When the next slide shows the same code, keep the same code block on screen. Change only the focus, and animate the opacity with a CSS transition of about 400ms.

Show only the lines the audience needs. Cut the rest and mark the cut with `…`.

## Story

Tell each case as short "given, when, then" steps. Use them when the case has a start state, an action and a result.

- Given: the start state.
- When: the action.
- Then: what happens.

Keep each statement to one short line. Show each step on its own slide, with one of these:

- A screenshot of the UI.
- The code.
- The content of a variable or the data.

Use the real values from the case. Do not make up values.

Ask the user for the screenshots. Take a screenshot yourself only after the user says yes.

## Stay neutral

Present the case only. Do not offer a solution, a fix or a recommendation.

Do not judge the code. Do not write words like "wrong", "bad", "should" or "bug" unless the user uses them first.

End the deck on the last "then" step. Do not add a summary slide or a conclusion slide.
