#!/usr/bin/env python3
"""Miso-Butter Silk Eggs - a 3-ingredient recipe that tastes expensive.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout. Deterministic: same bytes every run.
"""

import os
import sys

RECIPE = """Miso-Butter Silk Eggs

Three ingredients, nothing else: 4 eggs, 40g butter, 1 tbsp white miso.
No salt - miso is the salt, plus fermented depth. People will ask for
the secret ingredient. There isn't one. This is it.

Melt half the butter in a small pan on the lowest heat; whisk in the
miso until it dissolves into a glossy tan sauce. Keep warm, never
boiling. Beat the eggs just until the yolks break - streaks fine, foam
not. Pour into the miso butter and stir slowly, sweeping the base,
3-4 minutes. This is custard, not scramble: small soft curds folding
over themselves like wet silk. Off the heat while still slightly
underdone, stir in the remaining butter cold, in two pieces - it melts
into a shine and stops the cooking in the same motion.

Serve in a warmed bowl, curds piled high and glossed. First bite:
butter, then a slow savoury warmth like aged cheese and good stock.
Four eggs, one spoon of miso, four minutes - it eats like the dish a
hotel charges $28 for.
"""

TEXT = RECIPE.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the recipe against the assumed gate (1-1000 chars, UTF-8)."""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"recipe is not valid UTF-8: {exc}"
    n = len(text)
    if n < 1 or n > 1000:
        return f"recipe is {n} chars, outside the 1-1000 char gate"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        sys.stderr.write(f"error: {error}\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    sys.stdout.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
