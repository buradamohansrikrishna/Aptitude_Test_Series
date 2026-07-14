import re
import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    # Check for unclosed single quotes on a line (crude check, but effective for this file format)
    # The file format has each string on a single line usually.
    # Exclude escaped quotes
    clean_line = line.replace("\\'", "")
    if clean_line.count("'") % 2 != 0:
        print(f"Odd quotes at line {i+1}: {line.strip()}")
