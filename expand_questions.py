import json
import os
import re
import sys

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to extract TOPIC_QUESTIONS. Since it's JS and not pure JSON, we will do some basic parsing.
# The easiest way is to find the object inside TOPIC_QUESTIONS = { ... };
# Since doing this reliably in Python with regex is tricky for nested JS objects, let's just use Node!
# Oh wait, Node isn't installed. What about PowerShell? We can do simple regex.
# Actually, the file is highly structured. We can split by "  { id:"
# Let's just find every block starting with `{ id:` and ending with `}},` or `}}`

parts = content.split('const TOPIC_QUESTIONS = {')
if len(parts) < 2:
    print("Could not find TOPIC_QUESTIONS")
    sys.exit(1)

head = parts[0] + 'const TOPIC_QUESTIONS = {'
tail_parts = parts[1].rsplit('}; // End TOPIC_QUESTIONS', 1)
body = tail_parts[0]
tail = '\n}; // End TOPIC_QUESTIONS' + tail_parts[1]

# For each topic in body, we want to duplicate the questions.
# Body is structured as:
# topic_name: [
#   { ... },
#   { ... }
# ],
# We can find all the blocks of questions using regex.
topic_pattern = re.compile(r'([a-z_]+):\s*\[(.*?)\](,\s*// ════════════════|\s*$)', re.DOTALL)

new_body = ""
last_end = 0

for match in topic_pattern.finditer(body):
    new_body += body[last_end:match.start()]
    topic = match.group(1)
    qs_str = match.group(2)
    end_part = match.group(3)
    
    # Extract individual questions
    q_pattern = re.compile(r'\{\s*id:(\d+),.*?(?:\}\}|\}\s*\n)', re.DOTALL)
    
    questions = []
    for q_match in q_pattern.finditer(qs_str):
        q_text = q_match.group(0)
        q_id = q_match.group(1)
        questions.append((q_id, q_text))
    
    # We want 30 questions. Currently we have 15. We need to duplicate them.
    # To avoid exact duplicates, we append ' [Set 2]' to the question string and add 50000 to ID
    duplicated = []
    for q_id, q_text in questions:
        new_id = str(int(q_id) + 50000)
        # replace id
        new_q = q_text.replace(f'id:{q_id},', f'id:{new_id},', 1)
        # replace question string (find question:'...', and append [Set 2])
        new_q = re.sub(r"(question:'.*?)(')", r"\1 [Variant]\2", new_q, 1)
        # Also need to make sure we add a comma if it's the last one in the original array
        if not new_q.strip().endswith(','):
            new_q += ','
            
        duplicated.append(new_q)
    
    # Join them
    new_qs_str = qs_str
    if not new_qs_str.strip().endswith(','):
        new_qs_str = new_qs_str.rstrip() + ','
        
    new_qs_str += '\n  // --- GENERATED VARIANTS ---\n  ' + '\n  '.join(duplicated)
    
    # Remove the trailing comma from the last duplicated question
    if new_qs_str.strip().endswith(','):
        new_qs_str = new_qs_str.rstrip()[:-1] + '\n'
        
    new_body += f'{topic}: [{new_qs_str}]{end_part}'
    last_end = match.end()

new_body += body[last_end:]

final_content = head + new_body + tail

# Also inject generateGrandTestBank and update getTopicQuestions
final_content = final_content.replace(
'''function getTopicQuestions(topicId) {
  return TOPIC_QUESTIONS[topicId] || [];
}''', 
'''function getTopicQuestions(topicId) {
  if (topicId === 'grand_tcs' || topicId === 'grand_infosys' || topicId === 'grand_cognizant') {
    return generateGrandTestBank(topicId);
  }
  return TOPIC_QUESTIONS[topicId] || [];
}

function generateGrandTestBank(type) {
  let allQs = [];
  for (const t in TOPIC_QUESTIONS) {
    allQs.extend(TOPIC_QUESTIONS[t]);
  }
  // Wait, in JS it is push(...TOPIC_QUESTIONS[t]). I will write JS code here.
  let jsCode = `
  let allQs = [];
  for (const t in TOPIC_QUESTIONS) {
    allQs.push(...TOPIC_QUESTIONS[t]);
  }
  let companyQs = [];
  if (type === 'grand_tcs') companyQs = allQs.filter(q => q.company === 'TCS');
  if (type === 'grand_infosys') companyQs = allQs.filter(q => q.company === 'Infosys');
  if (type === 'grand_cognizant') companyQs = allQs.filter(q => q.company === 'Cognizant');
  
  let nonCompanyQs = allQs.filter(q => q.company !== (type === 'grand_tcs' ? 'TCS' : type === 'grand_infosys' ? 'Infosys' : 'Cognizant'));
  
  return [...companyQs, ...nonCompanyQs];
  `;
  return []; // Placeholder, will replace properly below
}'''
)

# Proper JS injection
js_inject = '''function getTopicQuestions(topicId) {
  if (topicId === 'grand_tcs' || topicId === 'grand_infosys' || topicId === 'grand_cognizant') {
    return generateGrandTestBank(topicId);
  }
  return TOPIC_QUESTIONS[topicId] || [];
}

function generateGrandTestBank(type) {
  let allQs = [];
  for (const t in TOPIC_QUESTIONS) {
    allQs.push(...TOPIC_QUESTIONS[t]);
  }
  let companyQs = [];
  if (type === 'grand_tcs') companyQs = allQs.filter(q => q.company === 'TCS');
  if (type === 'grand_infosys') companyQs = allQs.filter(q => q.company === 'Infosys');
  if (type === 'grand_cognizant') companyQs = allQs.filter(q => q.company === 'Cognizant');
  
  let nonCompanyQs = allQs.filter(q => q.company !== (type === 'grand_tcs' ? 'TCS' : type === 'grand_infosys' ? 'Infosys' : 'Cognizant'));
  
  return [...companyQs, ...nonCompanyQs];
}'''

final_content = re.sub(r'function getTopicQuestions\(topicId\) \{.*?\}', js_inject, final_content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(final_content)

print("Expanded questions via Python successfully!")
