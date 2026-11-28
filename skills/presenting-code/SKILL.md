---
name: presenting-code
description: "Makes a slide deck that presents a code case, like a bug or a behaviour, as given, when, then steps with focused code and a summary. Gives no fixes. Every deck uses the same template. Use when the user asks to present code, make slides about code, walk an audience through a case, or invokes /presenting-code."
---
Make a slide deck that presents the case. The audience draws the conclusions.

## The template

Every deck uses `template.html` in the folder of this skill. The template holds the design, the code highlight and the slide controls. This keeps all decks the same.

1. Copy `template.html` to a new file for the deck.
2. Fill in the two blocks marked `FILL IN`: the deck data and the code blocks.
3. Change nothing else. Do not change the CSS, the JavaScript or the fonts.

If a case needs something the template cannot show, tell the user. Change the template in this skill only after the user says yes, so that all later decks get the change.

## Output

Publish the deck with the Artifact tool, unless the user asks for another format. Do not use a Slides artifact type.

Publish each screenshot with the deck through `files`. Give its published path as `image`.

## The deck data

The deck data is JSON with a `title` and a list of `slides`. There are three slide types:

- `title`: the first slide. Give `title` and a one-line `subtitle`.
- `step`: one given, when or then step. Give `label`, `text` and one media: `code` or `image`.
- `summary`: the last slide. Give `explain` only. The template lists all the steps on the slide.

A `step` slide takes these fields:

- `label`: `given`, `when` or `then`.
- `text`: the statement, in one short line.
- `code`: the id of a code block. Add `focus` as a list of line numbers and ranges, for example `[3, "7-9"]`.
- `image`: the path of a screenshot. Add `alt`, a short text of what the screenshot shows.
- `caption`: optional. It replaces the caption of the code block.

## Code blocks

Put each code block in its own `<script type="text/plain">` tag. Give `data-code` as the id, `data-lang` as the Shiki language and `data-caption` as the file path.

Show the content of a variable or data as a code block too. Use `data-lang="json"` and give the variable name as the caption.

Show only the lines the audience needs. Cut the rest and mark the cut with a line that holds only `…`.

The template dims the lines outside `focus` to 50%. When the next slide shows the same code block, the template keeps the block and fades only the focus. To use this, give the next slide the same `code` id.

## Story

Tell each case as short "given, when, then" steps. Use more than one step with the same label when the case needs it.

- Given: the start state.
- When: the action.
- Then: what happens.

Use the real values from the case. Do not make up values.

Ask the user for the screenshots. Take a screenshot yourself only after the user says yes.

## Summary

End the deck on the summary slide. In `explain`, write two or three short sentences that tell what happens and why.

Do not add a conclusion slide or a slide with next steps.

## Stay neutral

Present the case only. Do not offer a solution, a fix or a recommendation, also not in the summary.

Do not judge the code. Do not write words like "wrong", "bad", "should" or "bug" unless the user uses them first.
