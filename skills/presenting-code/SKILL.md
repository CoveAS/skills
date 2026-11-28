---
name: presenting-code
description: "Makes a slide deck that presents a code case, like a bug or a behaviour, as turns of given, when, then with focused code and a summary. Gives no fixes. Every deck is built from a data file with the same template. Use when the user asks to present code, make slides about code, walk an audience through a case, or invokes /presenting-code."
---
Make a slide deck that presents the case. The audience draws the conclusions.

## The build

Each deck is a data file, `DECK.json`. The build script turns it into `DECK.html` next to it:

```shell
python3 <this skill folder>/build.py --root PROJECT DECK.json [DECK.json ...]
```

- `--root` is the project folder. Code file paths in the data start from it.
- The build reads the code lines from the files, so the slides show the real code and the real line numbers.
- The build stops with a message when a file, a line range or a focus line does not exist.
- `template.html` in this skill folder holds the design, the code highlight and the slide controls. This keeps all decks the same. Do not edit the HTML that the build writes. Change the data and build again.

If a case needs something the template cannot show, tell the user. Change the template or the build in this skill only after the user says yes, so that all later decks get the change.

## Output

Publish the deck with the Artifact tool, unless the user asks for another format. Do not use a Slides artifact type.

Publish each screenshot with the deck through `files`. Give its published path as `image`.

## The deck data

```json
{
  "title": "Database connect failure is not caught",
  "subtitle": "One line about the case",
  "turns": [
    {
      "given": [
        { "text": "The MySQL server is down",
          "code": { "file": "db_connect.php", "lines": ["1-12"] }, "focus": [9, 11] }
      ],
      "when": [
        { "text": "A visitor sends a request to api/login.php",
          "code": { "file": "api/login.php", "lines": ["1-5", "14-16"] }, "focus": [3] }
      ],
      "then": [
        { "text": "The body is empty or a PHP error page" },
        { "text": "the student sees \"The server returned an invalid response.\"",
          "code": { "file": "js/api.js", "lines": ["14-22"] }, "focus": ["16-19"] }
      ]
    }
  ],
  "explain": "Two or three short sentences on what happens and why."
}
```

- `title` and `subtitle`: the title slide.
- `turns`: one or more turns. Each turn has `given`, `when` and `then`, and each of them is a list of statements.
- `explain`: the text of the summary slide.

Each turn makes three slides: one given, one when and one then. All statements of one part show on the same slide, joined with "and". Write the second and later statements so they read well after "and".

A statement takes these fields:

- `text`: the statement, in one short line.
- `code`: optional. See "Code".
- `focus`: optional, with `code`. A list of file line numbers and ranges, for example `[3, "7-9"]`.
- `image`: optional, the path of a screenshot. Add `alt`, a short text of what the screenshot shows.
- `caption`: optional. It replaces the caption of the code or the image.

Give each statement one media at most. A slide shows the media of all its statements, one box under the other, so keep to one or two boxes on a slide.

## Code

Point at code in a file with `file` and `lines`. Give one range for each part, in order, for example `["1", "40-52", "59-70"]`. The build puts a `…` line between the parts, removes the shared indent and gives the file line numbers. The caption is the file path. Give `lang` only when the file extension does not tell the language.

Show only the lines the audience needs. Start PHP code with line 1 (`<?php`) where you can, so that the highlight works.

Show command output or the content of a variable as literal text: `{ "caption": "git ls-files", "lang": "text", "text": "..." }`. Use the real output. The lines count from 1.

The template dims the lines outside `focus` to 50%. When the next slide shows the same code with the same caption, the template keeps the box and moves only the focus.

## Story

Tell each case as one or more turns of given, when, then. Turns never mix. A case with two scenarios has two turns.

- Given: the start state.
- When: the action.
- Then: what happens.

Use the real values from the case. Do not make up values.

Ask the user for the screenshots. Take a screenshot yourself only after the user says yes.

## Summary

The template lists all turns on the last slide. In `explain`, write two or three short sentences that tell what happens and why.

Do not add a conclusion slide or a slide with next steps.

## Stay neutral

Present the case only. Do not offer a solution, a fix or a recommendation, also not in the summary.

Do not judge the code. Do not write words like "wrong", "bad", "should" or "bug" unless the user uses them first.
