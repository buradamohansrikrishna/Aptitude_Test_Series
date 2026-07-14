import re
import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# For each topic, remove the chunk starting with // --- GENERATED VARIANTS --- 
# and ending right before // --- GENERATED ---
# We can do this using a regex
new_content = re.sub(
    r"// --- GENERATED VARIANTS ---.*?// --- GENERATED ---",
    r"// --- GENERATED ---",
    content,
    flags=re.DOTALL
)

# Just in case there are lingering [Variant] questions that were somehow outside the comment blocks
# We should probably just clean it. The regex above should catch it.

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Stripped out the corrupted variants!")
