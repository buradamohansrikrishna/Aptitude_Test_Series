import os

filepath = os.path.join(os.path.dirname(__file__), 'js', 'topic_questions.js')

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

with open(filepath, 'a', encoding='utf-8') as f:
    f.write("\n" + js_functions + "\n")

print("Appended missing functions!")
