---
name: ui-recreate
description: |
  Turns a reference UI screenshot into a faithful recreation with original branding, first in Paper and then in code.
  Measures the grid, spacing scale, type scale and palette first, rebuilds one section at a time, and compares each section side by side with the reference.
  Use when someone says "recreate this UI", "copy this layout", "clone this screen", "match this screenshot", "rebuild this interface", "UI recreation", or "pixel match a reference".
metadata:
  version: "1.0.0"
---

# UI recreate

## Why it exists
A screenshot holds two kinds of thing. One is measurable structure: columns, gaps, type sizes, row heights, colours. The other is expression: the logo, the brand name, the copy, the photos, the icon style. A recreation is only worth making when the structure is copied exactly and the expression is replaced. Most failed recreations get this backwards. They match the pixels and keep the brand, or they change the brand and drift on spacing until the page looks like a different product.

The method below fixes the order. Measure first, so every value has a source number. Rebuild in sections, so drift shows up early. Compare side by side, so the eye checks alignment instead of guessing. Swap the brand last, with a checklist, so nothing from the reference survives by accident.

## Working rules
- The reference is for layout and measurement only. Never use its logos, brand names, copy, photos, icons or illustrations in the output.
- Measure before you build. Write the spec file (see `references/spec-template.json`) with grid, spacing, type and palette values before any Paper or code work.
- Snap every measured value to a scale. A value off the scale is a decision, and it needs a reason written next to it.
- Build one section at a time and compare each section before the next. Do not wait for a full-page check.
- Output is original branding. Use placeholder names such as "Product A", new marks, new copy and neutral placeholders for images.
- In Paper, follow the Paper rules: get the guide first, then create the artboard, write small groups, screenshot after each section, and call finish_working_on_nodes.
- Paper and code share one token set. The spec file is the source for both, so a value changed in one place is changed in the other.
- Use dense spacing. Rows are 32 to 40 px. Never stretch a row or a card to fill empty space.
- No em dashes or en dashes in the output copy, the spec notes or the docs.

## How to work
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

## Output spec
- **Paper**: one artboard per screen at the reference size (or fit-content height), named for the screen. Sections are named groups. A token sheet board (spacing, type, palette with hex labels) sits next to it when the work is handed on.
- **Code**: one HTML file with a CSS block, or one React component with a CSS file. Colours, spacing and type sizes are CSS custom properties under `:root`, with names such as `--color-accent` and `--space-4`.
- **Token block**: the `:root` block the code step starts from. Values come from the spec, not from memory.

```css
:root {
  --color-background: #FFFFFF;
  --color-surface: #F4F4F2;
  --color-text: #111111;
  --color-muted: #5C5C5C;
  --color-border: #DDDDDD;
  --color-accent: #1F4FD8;
  --space-1: 4px;
  --space-2: 8px;
  --space-4: 16px;
  --space-6: 24px;
  --text-sm: 14px;
  --text-base: 16px;
  --text-lg: 20px;
  --row-height: 40px;
}
```

- **Spec file**: `spec.json` with `spacing`, `fontSizes`, `colors`, and optional `lineHeights`, plus the notes fields from the template.
- **Checker output**: the OK, WARN and FAIL lines and the score from `scripts/check_tokens.py`.
- **Exports**: exports go where the user asks. Do not write exports into the skill's own `assets/` folder.

## 1. Measure before you draw
Before: opening Paper and drawing the header because it "looks about 64 px tall".
After: a spec with `containerMax: 1280`, `margin: 80`, 12 columns, 24 px gutter, and the header measured at 64 px tall with a source note.

## 2. Snap to one scale, then argue for exceptions
Before: gaps of 13, 15, 17 and 22 px scattered across a card.
After: gaps of 12, 16 and 24 px. The one 13 px value that stays has a note saying the reference shows it in a precision chart.

## 3. Colours come from flat areas
Before: a text colour picked from the middle of a bold heading's anti-aliased edge, which gives a value that is not in the design.
After: the text colour sampled from the thickest stroke of a body letter, and the background from an empty area, both written into the palette.

## 4. Use roles, not hex everywhere
Before: `color: #5C5C5C` written in twelve places.
After: `color: var(--color-muted)` with one `:root` definition, so the palette can change in one place when the brand swap lands.

## 5. Build in sections, not in one pass
Before: the whole dashboard written in one call, then a single screenshot with five problems at once.
After: header, then filter row, then list, then side panel, with a compare step after each. Problems show up one at a time.

## 6. Match rhythm, not just the pixels
Before: each element placed by eye so it looks right in one screenshot.
After: section tops and bottoms within 4 px of the reference, and row heights from the spec. Rhythm holds when the content changes length.

## 7. Compare at the same scale
Before: the reference at 1x and the build at 2x, judged by eye.
After: both captured at the same width and crop, flipped or overlaid, with the diff checklist run per section.

## 8. Never copy the mark
Before: the reference logo traced in vector and recoloured.
After: a new three-bar mark drawn from the accent colour, labelled as a placeholder mark until the real one exists.

## 9. Rewrite the copy, keep its length
Before: the reference headline with two words changed.
After: a new headline of the same length, in a new voice, with the same line count.

## 10. Replace photos with neutral placeholders
Before: a stock photo of a person in the reference's style, dropped into the same frame.
After: a flat tone block, the same size, with a caption. No filler images added to fill space.

## 11. Fill space with type and real content
Before: a tall empty card padded with a decorative illustration.
After: the card shrunk to its content, or the type and row count increased within the scale, so the card holds real information.

## 12. Dense rows, always
Before: list rows of 64 px stretched to fill a 600 px card.
After: rows of 40 px in a card that is 400 px tall, with the empty space left for the reader or removed.

## 13. Never reuse the reference icon set
Before: the reference's icon set copied into `assets/` because it "matched".
After: icons from a set you have a licence for, or drawn for this build, with the same stroke width and size from the spec.

## 14. Keep the number, change the name
Before: the reference's sample customer names left in a table.
After: invented names such as "Sample Person", with the same column widths and the same number formats.

## 15. Check the work with the script every time
Before: "looks right to me" after a visual pass.
After: `python -I scripts/check_tokens.py --spec spec.json --css app.css` returning 100 for a clean build, with every WARN decided in writing.

## 16. Say what was not copied
Before: a silent swap with no note on what was measured and what was replaced.
After: a short note in the handoff listing the measured values, the replaced brand elements and the placeholders still open.

## When not to act
- The reference is the user's own product and they want the same UI for a new build with a new brand. Still swap the brand. Keep the layout and say so.
- The request is to copy a competitor's live product, its logo, or its copy for use in marketing. Decline the copy and offer a layout study with an original brand instead.
- The screenshot is too small or blurred to measure. Ask for a larger capture before writing a spec.
- The reference is a photo of a physical object or a printed page with curvature. Measure only if the user accepts approximate values.
- The user wants a pixel-perfect match to a live site across all states. This skill covers one screen state. Ask for the states and build them one by one.

## What to return
- The Paper board link or the code file path, and the spec file path.
- The checker output: the score (for example "Score: 100/100") and any WARN kept, with one line on why.
- A short list of what was measured, what was replaced, and what is still a placeholder.
- One line confirming no brand names, logos, copy, photos or icons from the reference are in the output.

## References
- `references/measuring-checklist.md`: grid, spacing, type, colour sampling, reading a screenshot without copying its assets.
- `references/rebuild-and-compare.md`: section-by-section rebuild, side-by-side comparison, the diff checklist, and the Paper step.
- `references/brand-swap-checklist.md`: rename, logo, copy, sample data, imagery and icon checks, with a quick test.
- `references/spec-template.json`: the spec fields the checker reads.
- `scripts/check_tokens.py`: checks a built CSS file against the spec. Samples are in `scripts/examples/`.
