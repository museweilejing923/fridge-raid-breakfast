"""Fridge-Raid Power Toast: a ten-minute high-protein student breakfast."""
import os, sys
ENTRY = "Fridge-Raid Power Toast — 10 minutes, about $1.20. Ingredients: 2 eggs, 80 g frozen mixed vegetables, 1 slice bread, 40 g oats, 100 g Greek yogurt, 1 tsp oil, salt and pepper. 1) Minutes 0–2: heat oil in a pan, add frozen vegetables; whisk eggs with salt and pepper. 2) Minutes 2–5: pour eggs over vegetables, stir gently into a soft scramble; toast the bread. 3) Minutes 5–7: stir oats into 150 ml hot water, cover and let stand. 4) Minutes 7–9: pile scramble onto toast; spoon yogurt over oats. 5) Minute 9–10: taste, add pepper or hot sauce, eat. Protein: about 29 g (eggs 12 g, yogurt 10 g, oats 5 g, bread and vegetables 2 g). Swap: cheese on the toast, or peanut butter stirred into the oats."
MAX_LEN = 1000
REQUIRED_PARTS = ("Fridge-Raid Power Toast", "2 eggs", "80 g frozen mixed vegetables", "Protein: about 29 g")
STEP_MARKS = ("1)", "2)", "3)", "4)", "5)")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Stop with a clear reason on stderr and a failing exit code."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(text):
    """Check the recipe fits the gate shape."""
    if text.strip() == "": reject("recipe is blank")
    if text != text.strip(): reject("recipe carries leading or trailing whitespace")
    if "  " in text: reject("recipe carries a double space")
    if len(text) > MAX_LEN: reject(f"recipe runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in text): reject("recipe carries a control character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        reject("recipe is not encodable as UTF-8")
def validate_voice(text):
    """Check the recipe keeps its name, amounts, steps, and protein."""
    for part in REQUIRED_PARTS:
        if part not in text: reject(f"recipe must keep {part}")
    for step in STEP_MARKS:
        if step not in text: reject(f"recipe must keep step {step}")
    if "Protein:" not in text: reject("recipe must state its protein")
def check_entry(text):
    """Run every recipe check in order."""
    validate_shape(text)
    validate_voice(text)
def emit(path):
    """Write the expected bytes to the output file."""
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    """Read the output back and require a byte-for-byte match."""
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
