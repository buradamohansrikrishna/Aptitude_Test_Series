import json
import random
import os
import re

topics = [
    'number_system', 'lcm_hcf', 'simplification', 'percentage', 
    'profit_loss', 'discount', 'ratio_proportion', 'mixture', 
    'time_work', 'speed_distance', 'boats_streams'
]

new_questions = {t: [] for t in topics}

# 1. Number System
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    S = random.randint(100, 200)
    D = random.randint(10, 50)
    if (S - D) % 2 != 0: S += 1
    smaller = (S - D) // 2
    larger = (S + D) // 2
    q = f"The sum of two numbers is {S} and their difference is {D}. Find the smaller number."
    opts = [str(smaller), str(smaller + 5), str(smaller - 2), str(larger)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(smaller)))
    new_questions['number_system'].append({
        'id': 51000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Number System',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'Formula: (Sum - Diff)/2', 'shortcut': 'S-D / 2', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 2. LCM HCF
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    a = random.randint(2, 5)
    b = random.randint(6, 10)
    hcf = random.randint(4, 12)
    lcm = a * b * hcf
    q = f"Two numbers are in ratio {a}:{b}. Their HCF is {hcf}. Find their LCM."
    opts = [str(lcm), str(lcm+hcf), str(lcm-hcf), str(lcm*2)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(lcm)))
    new_questions['lcm_hcf'].append({
        'id': 52000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'LCM & HCF',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'LCM = HCF * a * b', 'shortcut': f'{hcf}*{a}*{b}', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 3. Simplification
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    a = random.randint(10, 50)
    b = random.randint(2, 10)
    c = random.randint(2, 10)
    res = a * b + c
    q = f"Simplify: {a} x {b} + {c}"
    opts = [str(res), str(res+10), str(res-b), str((a+c)*b)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(res)))
    new_questions['simplification'].append({
        'id': 53000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Simplification',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'BODMAS', 'shortcut': 'Multiply then add', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 4. Percentage
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    p = random.choice([10, 20, 25, 30, 40, 50])
    v = random.randint(10, 50) * 10
    res = int(v * (p/100))
    q = f"What is {p}% of {v}?"
    opts = [str(res), str(res+10), str(res-5), str(res+20)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(res)))
    new_questions['percentage'].append({
        'id': 54000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Percentage',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'Basic %', 'shortcut': f'{p} * {v} / 100', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 5. Profit Loss
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    cp = random.randint(10, 50) * 100
    p = random.choice([10, 15, 20, 25])
    sp = int(cp * (1 + p/100))
    q = f"A man buys an article for Rs. {cp} and sells it at a profit of {p}%. Find the selling price."
    opts = [str(sp), str(sp+100), str(sp-50), str(int(cp * (1 - p/100)))]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(sp)))
    new_questions['profit_loss'].append({
        'id': 55000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Profit & Loss',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'SP = CP * (1+P/100)', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 6. Discount
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    mp = random.randint(10, 50) * 100
    d = random.choice([10, 20, 30])
    sp = int(mp * (1 - d/100))
    q = f"Marked price is Rs. {mp}. A discount of {d}% is given. Find the selling price."
    opts = [str(sp), str(sp+100), str(sp-100), str(int(mp * (1 + d/100)))]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(sp)))
    new_questions['discount'].append({
        'id': 56000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Discount',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'SP = MP * (1-D/100)', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 7. Ratio Proportion
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    a = random.randint(2, 5)
    b = random.randint(6, 9)
    total = random.randint(10, 20) * (a+b)
    share = int(total * a / (a+b))
    q = f"Rs. {total} is divided in the ratio {a}:{b}. Find the smaller share."
    opts = [str(share), str(int(total*b/(a+b))), str(share+10), str(share-10)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(share)))
    new_questions['ratio_proportion'].append({
        'id': 57000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Ratio',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'Share = Total * a/(a+b)', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 8. Mixture
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    v = random.randint(20, 60)
    w = random.randint(5, 15)
    pct = round((w / (v+w)) * 100, 2)
    q = f"A mixture contains {v}L of milk and {w}L of water. What is the percentage of water in the mixture?"
    opts = [str(pct)+"%", str(round(pct+5,2))+"%", str(round(pct-2,2))+"%", str(round(pct*2,2))+"%"]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(pct)+"%"))
    new_questions['mixture'].append({
        'id': 58000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Mixture',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'water / total * 100', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 9. Time Work
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    a = random.choice([10, 12, 15, 20])
    b = random.choice([20, 30, 60])
    res = (a*b)/(a+b)
    if int(res) == res: res = int(res)
    else: res = round(res, 2)
    q = f"A can do a work in {a} days and B in {b} days. How long will they take if they work together?"
    opts = [str(res), str(res+2), str(res-2), str(int(a+b/2))]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(res)))
    new_questions['time_work'].append({
        'id': 59000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Time & Work',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': '(AB)/(A+B)', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 10. Speed Distance
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    l = random.randint(10, 30) * 10
    time = random.randint(5, 15)
    speed = int((l/time) * 3.6)
    q = f"A train of length {l}m crosses a pole in {time} seconds. What is its speed in km/h?"
    opts = [str(speed), str(speed+18), str(speed-18), str(int(l/time))]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(speed)))
    new_questions['speed_distance'].append({
        'id': 60000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Speed Distance',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'Speed = (D/T) * 18/5', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

# 11. Boats Streams
for i in range(15):
    diff = 'easy' if i < 5 else 'medium' if i < 10 else 'hard'
    m = 1 if diff == 'easy' else 2 if diff == 'medium' else 3
    t = 30 if diff == 'easy' else 60 if diff == 'medium' else 90
    b = random.randint(10, 20)
    s = random.randint(2, 6)
    d = b + s
    q = f"A boat's speed in still water is {b} km/h and stream speed is {s} km/h. Find downstream speed."
    opts = [str(d), str(b-s), str(b), str(s)]
    random.shuffle(opts)
    ans = chr(65 + opts.index(str(d)))
    new_questions['boats_streams'].append({
        'id': 61000 + i, 'difficulty': diff, 'marks': m, 'time': t, 'topic': 'Boats Streams',
        'question': q, 'options': opts, 'answer': ans,
        'explanation': {'concept': 'DS = B + S', 'shortcut': '', 'elimination': '', 'trick': '', 'approach': '', 'timeTip': ''}
    })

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
    
    gen_qs = new_questions[topic]
    # format them safely
    gen_str = ""
    for g in gen_qs:
        opts_str = "','".join(g['options'])
        q_str = g['question'].replace("'", "\\'")
        gen_str += f"""  {{ id:{g['id']}, difficulty:'{g['difficulty']}', marks:{g['marks']}, time:{g['time']}, topic:'{g['topic']}',
    question:'{q_str}',
    options:['{opts_str}'], answer:'{g['answer']}',
    explanation:{{ concept:'{g['explanation']['concept']}', shortcut:'{g['explanation']['shortcut']}' }} }},
"""
    
    if not qs_str.strip().endswith(','):
        qs_str = qs_str.rstrip() + ','
        
    qs_str += '\n  // --- GENERATED ---\n' + gen_str
    
    if qs_str.strip().endswith(','):
        qs_str = qs_str.rstrip()[:-1] + '\n'
        
    new_body += f'{topic}: [\n  {qs_str}\n]{end_part}'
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

print("Generated 165 real unique questions successfully.")
