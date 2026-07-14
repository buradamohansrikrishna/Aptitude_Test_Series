import re
import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all newlines inside question:'...' with a space
def fix_newlines(match):
    inner = match.group(1).replace('\n', ' ')
    return f"question:'{inner}',{match.group(2)}"

content = re.sub(r"question:'(.*?)',(\s*options:)", fix_newlines, content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed newlines in questions.")
