# The 2027 Chaos Forecast Open (u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
# Writes one line, at most 140 chars, forecasting how chaotic the 2027 economic
# crisis will be, to /output/entry.txt. Gate (RULES.txt): UTF-8 text of 1-140
# chars, not only whitespace. The line below is 114 chars.
import os

LINE = "2027: the economy won't crash, it'll just blue-screen \u2014 everything frozen, nothing saved, and IT blaming the user."

assert LINE.strip(), "entry must not be blank (gate: 1-140 non-whitespace chars)"
assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
