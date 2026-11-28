# cove

Skills for Claude Code. Each skill sets how Claude works with you, not what Claude knows.

## Install

```
/plugin marketplace add CoveAS/skills
/plugin install skills@cove
```

To install from a local clone, give the path instead:

```
/plugin marketplace add ~/Tools/skills
/plugin install skills@cove
```

## Updates

```
/plugin update skills@cove
```

The plugin declares no version, so each commit counts as a new one. `claude plugin validate` warns about the missing version. That warning is expected.

## The skills

Most skills start when you invoke them, for example `/working`.

| Skill | What it does |
| --- | --- |
| `chatting` | Answers in short chat messages, one thing at a time. |
| `creating-pr` | Writes the title and body of a pull request, then opens it. |
| `deciding` | Makes the obvious choices, and sends choices of taste back to you. |
| `dumping-session` | Captures the essence of a session: the files, the problems, the decisions and the next step. |
| `outlining` | Asks one question per turn until the task is clear, then writes the outline. |
| `planning` | Turns an agreed specification into numbered implementation steps. |
| `presenting-code` | Makes a slide deck that presents a code case as given, when, then steps. Gives no fixes. |
| `scoping-projects` | Interviews you into a mission statement, a style guide and build phases. |
| `sniffing` | Names the worst code smells in code you point at, as a keyword list. |
| `specifying` | Fills a fixed list of items, then writes the agreement you sign off before any code. |
| `stating-problems` | Writes a short problem brief: the problem, the facts, the behaviour now and wanted, the key files. |
| `step-by-step` | Does one step at a time, and asks before each judgment call. |
| `storytelling-as-a-business-owner` | Writes a user story as a business owner who wants a result, not software. |
| `understanding` | Builds a shared understanding of the task before any work starts. |
| `working` | Runs the path investigate, discuss, plan, do. You pick where to get on and off. |
| `working-with-agents` | Runs `working`, but a sub-agent takes the choices it can and gives you the rest with the code to answer them. |
| `working-with-systemone` | Runs `working-with-agents`, but a local decision model on llama.cpp scores each choice. Claude takes the sure ones. |
| `worktreeing` | Moves the session into a git worktree, so the main checkout stays free. |
| `writing-system-docs` | Conventions for documents that explain how a system works. |

## License

MIT
