"""Write the one line to your boss you'd never send.

The entry is a single 116-character line. It is written verbatim,
with no trailing newline, to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when that variable is not set).
"""

import os

# The final line, kept exactly as submitted.
LINE = "You ran a 47-minute 'Quick Question' meeting to ask why my calendar is all meetings, so I'm replying-all: found one."
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(LINE)
