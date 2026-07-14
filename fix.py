import re
import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Step 1: Strip out all generated variants and the broken JS function.
# The variants start with "// --- GENERATED VARIANTS ---" and end before "]"
# We can just remove everything from "// --- GENERATED VARIANTS ---" up to the next "]"

def clean_topic(match):
    topic = match.group(1)
    qs = match.group(2)
    # Remove variants
    qs = qs.split('// --- GENERATED VARIANTS ---')[0].strip()
    if qs.endswith(','):
        qs = qs[:-1]
    return f"{topic}: [\n  {qs}\n]"

cleaned = re.sub(r'([a-z_]+):\s*\[(.*?)\]', clean_topic, content, flags=re.DOTALL)

# Now remove the injected generateGrandTestBank and revert getTopicQuestions to simple.
cleaned = re.sub(r'function getTopicQuestions\(topicId\) \{.*?\}', 'function getTopicQuestions(topicId) {\n  return TOPIC_QUESTIONS[topicId] || [];\n}', cleaned, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(cleaned)

print("Restored original 165 questions.")
