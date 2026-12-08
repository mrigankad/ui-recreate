<p align="center"><img src="assets/logo.png" width="88" alt="ui-recreate logo"></p>
<h1 align="center">ui-recreate</h1>
<p align="center">Rebuilds a reference UI in Paper and code from measured tokens, with original names and copy.</p>
<p align="center"><a href="https://github.com/mrigankad/ui-recreate/releases"><img src="https://img.shields.io/github/v/release/mrigankad/ui-recreate?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="ui-recreate"></p>
## What it does
Turns a reference UI screenshot into a faithful recreation with original branding, first in Paper and then in code. Measures the grid, spacing scale, type scale and palette first, rebuilds one section at a time, and compares each section side by side with the reference. Use when someone says "recreate this UI", "copy this layout", "clone this screen", "match this screenshot", "rebuild this interface", "UI recreation", or "pixel match a reference".

## How it works
1. **Read the reference once, end to end.** Name each section from top to bottom (header, title block, list, side panel, footer). Note the screen size in px and the state shown.
2. **Measure the grid.** Container width, outer margin, column count and gutter, using `references/measuring-checklist.md`. Record them in the spec.
3. **Measure the spacing and type.** Record the distinct gaps and padding values, snap them to a 4 or 8 px base, and list five to six font sizes with their line heights.
4. **Sample the palette.** Take six to eight colours from flat areas with a colour picker. Write them as uppercase hex in the spec, with a role name for each.
5. **Write the spec.** Fill `references/spec-template.json` as `spec.json`. Keep the `_source` line honest about the screenshot and any value you could not measure.
6. **Plan the brand swap.** Write the new name, the new mark idea, the new copy voice and the placeholder for each photo or illustration. Use `references/brand-swap-checklist.md`.
7. **Rebuild section by section.** Start with the frame (container, margin, section tops and bottoms). Then fill each section, largest element first. In Paper, write one group per call and screenshot after each section. In code, one section per edit, then render it.
8. **Compare side by side.** Put the build and the reference at the same width. Run the diff checklist in `references/rebuild-and-compare.md` for that section. Fix the drift before moving on.
9. **Check and fix.** Build the CSS (or the component styles) and run `python -I scripts/check_tokens.py --spec spec.json --css app.css`. Fix every FAIL. Decide each WARN and write the reason. Run again until there are no FAILs and the score is at least 90.
10. **Final pass and brand check.** Compare the full page once more at the reference width and at about 768 px. Search the output for the reference's name and any brand word, and confirm no asset came from the reference folder.

## Install
```sh
git clone https://github.com/mrigankad/ui-recreate ~/.claude/skills/ui-recreate
```
Restart Claude Code, then ask for it by name or run `/ui-recreate`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_tokens.py scripts/examples/app.bad.css
```

## The rules (16)
| # | Rule |
|---|---|
| 1 | Measure before you draw |
| 2 | Snap to one scale, then argue for exceptions |
| 3 | Colours come from flat areas |
| 4 | Use roles, not hex everywhere |
| 5 | Build in sections, not in one pass |
| 6 | Match rhythm, not just the pixels |
| 7 | Compare at the same scale |
| 8 | Never copy the mark |
| 9 | Rewrite the copy, keep its length |
| 10 | Replace photos with neutral placeholders |
| 11 | Fill space with type and real content |
| 12 | Dense rows, always |
| 13 | Never reuse the reference icon set |
| 14 | Keep the number, change the name |
| 15 | Check the work with the script every time |
| 16 | Say what was not copied |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/brand-swap-checklist.md` | brand swap checklist |
| `references/measuring-checklist.md` | measuring checklist |
| `references/rebuild-and-compare.md` | rebuild and compare |
| `references/spec-template.json` | spec template |
| `scripts/check_tokens.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
