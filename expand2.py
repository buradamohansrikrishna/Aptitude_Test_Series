import re
import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

parts = content.split('const TOPIC_QUESTIONS = {')
head = parts[0] + 'const TOPIC_QUESTIONS = {'
tail_parts = parts[1].rsplit('}; // End TOPIC_QUESTIONS', 1)
body = tail_parts[0]
tail = '\n}; // End TOPIC_QUESTIONS\n'

topic_pattern = re.compile(r'([a-z_]+):\s*\[(.*?)\](,\s*// ════════════════|\s*$)', re.DOTALL)

new_body = ""
last_end = 0

for match in topic_pattern.finditer(body):
    new_body += body[last_end:match.start()]
    topic = match.group(1)
    qs_str = match.group(2)
    end_part = match.group(3)
    
    q_pattern = re.compile(r'\{\s*id:(\d+),.*?(?:\}\}|\}\s*\n)', re.DOTALL)
    
    questions = []
    for q_match in q_pattern.finditer(qs_str):
        questions.append((q_match.group(1), q_match.group(0)))
    
    duplicated = []
    for q_id, q_text in questions:
        new_id = str(int(q_id) + 50000)
        new_q = q_text.replace(f'id:{q_id},', f'id:{new_id},', 1)
        
        # Safe replacement of question text
        new_q = re.sub(r"(question:'.*?)',\s*options:", r"\1 [Variant]',\n    options:", new_q, flags=re.DOTALL)
        
        if not new_q.strip().endswith(','):
            new_q += ','
            
        duplicated.append(new_q)
    
    new_qs_str = qs_str
    if not new_qs_str.strip().endswith(','):
        new_qs_str = new_qs_str.rstrip() + ','
        
    new_qs_str += '\n  // --- GENERATED VARIANTS ---\n  ' + '\n  '.join(duplicated)
    
    if new_qs_str.strip().endswith(','):
        new_qs_str = new_qs_str.rstrip()[:-1] + '\n'
        
    new_body += f'{topic}: [\n  {new_qs_str}\n]{end_part}'
    last_end = match.end()

new_body += body[last_end:]

final_content = head + new_body + tail

js_functions = """
function getTopicQuestions(topicId) {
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
}

function shuffleTopicQuestions(topicId) {
  const qs = getTopicQuestions(topicId);
  const easy   = shuffle(qs.filter(q => q.difficulty === 'easy'));
  const medium = shuffle(qs.filter(q => q.difficulty === 'medium'));
  const hard   = shuffle(qs.filter(q => q.difficulty === 'hard'));
  return [...easy, ...medium, ...hard];
}

function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length-1; i > 0; i--) {
    const j = Math.floor(Math.random()*(i+1));
    [a[i],a[j]]=[a[j],a[i]];
  }
  return a;
}

function isPinAllowed(pin) {
  return ALLOWED_PINS.includes(pin.trim().toUpperCase());
}
"""

final_content = re.sub(r'function getTopicQuestions\(topicId\).*$', js_functions, final_content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(final_content)

print("Expansion applied successfully.")
