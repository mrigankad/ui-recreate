# Section-by-section rebuild and side-by-side comparison

Build one section at a time. Compare each section against the reference before starting the next. A single full-page build with one check at the end hides drift until it is expensive to fix.

## Step 1. Split the reference into sections
- Name each band from top to bottom: header, hero or title block, filter row, content list, side panel, footer.
- A section is a region with its own grid or its own spacing rhythm. Do not split inside a card.
- Write the section list into the spec file under `sections` if the build tracks them.

## Step 2. Build the frame first
- Set the container width, outer margin and column count from the spec.
- Add the section wrappers with their vertical padding only. No text yet.
- Compare the frame against the reference at the same scale. Check that section tops and bottoms land at the same y positions within 4 px.

## Step 3. Fill each section with real structure
- Place the largest element first (title, main chart, primary list), then the secondary items.
- Use the spacing tokens only. If a gap is missing from the scale, pick the nearest step and note it.
- Use the type scale only. Set line heights from the spec too.
- Use placeholder text (see the brand swap checklist) so line lengths match the reference.

## Step 4. Compare side by side
- Put the reference and the build at the same width. Crop both to the same region.
- Overlay them at 50 percent opacity or flip between them. Look for shifted edges, not for small colour differences first.
- For each section, run the diff checklist below. Record the result in one line per section.

## Diff checklist (run per section)
1. **Position.** Left and right edges of the main column match within 2 px.
2. **Vertical rhythm.** Section top and bottom match within 4 px. Each row height matches the spec.
3. **Spacing.** Gaps between siblings match the spacing scale. No gap is 2 px off a scale step.
4. **Type.** Each text style uses a scale size and line height. Weight matches (regular, medium, bold).
5. **Colour.** Each role uses a palette value. Text and background pair meets 4.5:1 for body text.
6. **Alignment.** Repeated rows share vertical lanes for icons and trailing actions. Use fixed-width slots for icons.
7. **Density.** Rows are 32 to 40 px. Cards are not stretched to fill empty space.
8. **Clipping.** Nothing is cut at the container edge. Long labels truncate with an ellipsis where the reference does.
9. **Empty space.** Any large empty area is checked against the reference. If the reference has it, keep it. If it appeared from a layout slip, fix it.

## Step 5. Run the checker
- Build the CSS (or the component styles) and run `python -I scripts/check_tokens.py --spec spec.json --css app.css`.
- Fix every FAIL. Decide each WARN. Keep a WARN only when the reference has that exact value and you can say why.
- Run again until there are no FAILs.

## Step 6. Final pass
- View the whole page at the reference width. Compare the overall weight of the page: where the dark areas sit, where the eye lands first.
- Check at one narrower width (about 768 px) that the layout does not break. Layout rules come from the reference, but a responsive collapse is still needed for code.

## Common drift causes
- Using 15 px for body text because it looked close. Snap to 14 or 16 and compare again.
- Adding a shadow to a card that had only a border.
- Fixing a gap with a margin on a child, which then breaks the parent's padding. Use gap on the parent.
- Stretching a table row to match a taller neighbour. Shrink the neighbour instead.
- Matching a wrong colour because it was sampled from anti-aliased text.

## Paper step (when the build starts in Paper)
- Create the artboard at the reference size. Use the default size only when the reference size is unknown.
- Write one visual group per write_html call: a header, one row, a card shell, a footer.
- Take a screenshot after each section. Compare against the reference and fix before the next section.
- Finish with the artboard set to fit content height, then run finish_working_on_nodes.
