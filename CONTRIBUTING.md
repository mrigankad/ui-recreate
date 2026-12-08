# Contributing

## Adding a measured token case
1. Add a spec file under `scripts/examples/` with the new scale values.
2. Add a CSS file that uses only those values, and one that drifts, so both sides of the checker are covered.
3. Run the checker on each pair and note the score in the pull request.

## Changing the checker
- Keep it standard library only, and keep the exit code at 0.
- Keep the OK, WARN and FAIL output format. Scoring is 100 minus 2 per WARN and 10 per FAIL, floor at 0.
- Any new property must be added to the property list at the top of `scripts/check_tokens.py` with a note.

## Testing
```sh
python -I scripts/check_tokens.py --spec scripts/examples/spec.sample.json --css scripts/examples/app.good.css
python -I scripts/check_tokens.py --spec scripts/examples/spec.sample.json --css scripts/examples/app.bad.css
```
The good sample must score 100 and the bad sample must have at least one FAIL.

## Style
Plain words, no em or en dashes, no monospace display faces in examples. Examples use neutral placeholder names such as "Product A". Do not add company names, personal names or screenshots of client work.

## Reference material
Do not add logos, photos, icons or copy from any product to this repository. Measurements and placeholders only.
