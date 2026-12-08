# Measuring checklist

Measure the reference before writing any HTML. Every value you put in the build should trace back to a number written in the spec file.

## 0. Get the right reference
- Use one screenshot at a known size. Write the width and height in px in the spec `_source` field.
- Prefer a 1x or 2x capture with no browser chrome. If the screenshot is scaled, divide measured values by the scale factor before anything else.
- Note the state shown (empty, loaded, hover). Measure one state and say which one.

## 1. Container and grid
- **Container width.** Measure the left and right edge of the main content block, not the window. Record it as `containerMax`. A 1440 px wide screen with content from x = 80 to x = 1360 gives 1280.
- **Outer margin.** Distance from the screen edge to the container edge. Record as `margin`.
- **Columns and gutter.** Find two cards or text blocks side by side. The gap between them is the gutter. Count how many equal columns fit in the container: `(containerMax - (columns - 1) * gutter) / columns` should give a whole number or a clean fraction. If not, you have the wrong column count.
- Common results: 12 columns with a 24 px gutter, 8 columns with a 16 px gutter, or a single column with a 640 px measure for reading text.

## 2. Spacing scale
- Pick a base of 4 px. Use 8 px only if every measured gap is a multiple of 8.
- Measure gaps between sibling elements, padding inside cards, and the gap between a heading and its body. Round each to the nearest step of the base.
- Write the distinct values as the `spacing` list. Expect 6 to 10 values. More than 12 means the reference is not using a scale, so round harder.
- Do not record every 1 px difference. Two gaps of 14 and 16 px are both 16 px unless the reference is a precision product (a chart or an engineering tool).

## 3. Type scale
- Measure cap height or x-height of each text style with a ruler on the image, then estimate the font size. For a known font, the cap height is about 0.7 times the font size for most sans serifs.
- Cross-check with line spacing: a 16 px body with 24 px leading is a 1.5 ratio. Record the pair.
- Pick the sizes present in the reference, then snap them to a scale. Measure the ratio between adjacent steps. A median between 1.2 and 1.33 is a usable scale. Record five to six sizes in `fontSizes`.
- Keep body text at 16 px or larger. Keep labels at 14 px or larger unless the reference is a dense data table. Dense tables may use 12 to 13 px for captions, but record that as a deliberate exception.

## 4. Row heights and density
- Measure the height of one table row, list row, or nav item. Record it in `rows`.
- Dense product UIs use 32 to 40 px rows. Do not stretch rows to fill a tall card. If the card looks empty, the card is too big, so shrink it.

## 5. Colour sampling
- Do not guess colours by eye. Use a colour picker in an image editor, or the eyedropper in a browser devtools tab on a screenshot, and read the hex value.
- Sample each role from a flat area, away from anti-aliased edges: text colour from the thickest stroke, background from an empty area, border from a 1 px line sampled at its centre.
- Expect five to eight distinct colours. Snap near-duplicates (for example #FEFEFE and #FFFFFF) to one value.
- Keep the palette in the spec as uppercase #RRGGBB. The checker reads only that form in the spec.
- If the reference has a gradient or a photo behind a flat area, sample the flat part and say the gradient is not copied.

## 6. Radius, borders and shadows (record, do not copy blindly)
- Radius: measure the corner on a large card. Snap to 4, 8, 12 or 16 px.
- Border: width is usually 1 px. Colour comes from the palette, not from a shadow.
- Shadow: note whether there is one, and its offset and blur. Skip shadow measurement if the reference has none.

## 7. Reading a screenshot without copying its assets
- Measure from the image. Do not extract icons, logos, photos, fonts or illustrations from the reference. Only the numbers leave the image.
- Write down what each element is, then describe it in your own words. "Circular avatar, 32 px" is enough. Do not trace the shape of a third party's icon.
- If a value cannot be measured (blurred text, cropped edge), write the assumption in the spec `_source` line and mark it. Do not invent precision.

## 8. Recording the result
- Fill `references/spec-template.json` or the equivalent. Keep `_source` filled in.
- Run `python -I scripts/check_tokens.py --spec spec.json --css app.css` after the build. A spec with fewer than five spacing values or fewer than three colours is too thin to check against, so measure more.

## Quick reject list
- The grid has no clean column count.
- The spacing list has more than 12 values.
- The palette has more than 8 distinct colours without a reason.
- Any measured body text is under 16 px and is not a deliberate caption.
