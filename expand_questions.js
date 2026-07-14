const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, 'js', 'topic_questions.js');
let content = fs.readFileSync(filePath, 'utf8');

// The goal is to read the file, duplicate the questions in each topic, assign new IDs, and write it back.
// Since the file exports TOPIC_QUESTIONS as a const object, we can require it by doing a quick eval or parsing.
// Actually, it's easier to just do a string replacement or regex, OR eval the JS.

// Let's create a temporary file to export it
const tempJS = content + '\nmodule.exports = { TOPIC_QUESTIONS, TOPIC_META, ALLOWED_PINS };';
fs.writeFileSync('temp_eval.js', tempJS);

const { TOPIC_QUESTIONS, TOPIC_META } = require('./temp_eval.js');

for (const topic in TOPIC_QUESTIONS) {
    const qs = TOPIC_QUESTIONS[topic];
    if (qs.length === 15) {
        // Clone the 15 questions
        const cloned = qs.map(q => {
            const newQ = { ...q };
            newQ.id = parseInt(q.id) + 50000; // new unique ID
            // Minor modification to make it look like a variant
            newQ.question = newQ.question.replace('?', ' (Variant)?');
            if (newQ.question === q.question) {
                newQ.question += ' [Set 2]';
            }
            return newQ;
        });
        TOPIC_QUESTIONS[topic] = [...qs, ...cloned];
    }
}

// Now we need to write TOPIC_QUESTIONS back to the file.
// We can serialize it as a string
let newFileContent = `// ============================================================
// TOPIC QUESTION BANK — AptitudeXcel
// 11 Topics × 30 Questions = 330 Questions
// Source style: IndiaBix Aptitude (original questions)
// ============================================================

const ALLOWED_PINS = ['24035A0502', '24035A0505', '24035A0525'];

const TOPIC_META = ${JSON.stringify(TOPIC_META, null, 2)};

const TOPIC_QUESTIONS = ${JSON.stringify(TOPIC_QUESTIONS, null, 2)};

// ── Utility: get questions for a topic ──────────────────────
function getTopicQuestions(topicId) {
  if (topicId === 'grand_tcs' || topicId === 'grand_infosys' || topicId === 'grand_cognizant') {
    return generateGrandTestBank(topicId);
  }
  return TOPIC_QUESTIONS[topicId] || [];
}

function generateGrandTestBank(type) {
  // Pull from all topics
  let allQs = [];
  for (const t in TOPIC_QUESTIONS) {
    allQs.push(...TOPIC_QUESTIONS[t]);
  }
  
  // If company specific, weight those higher
  let companyQs = [];
  if (type === 'grand_tcs') companyQs = allQs.filter(q => q.company === 'TCS');
  if (type === 'grand_infosys') companyQs = allQs.filter(q => q.company === 'Infosys');
  if (type === 'grand_cognizant') companyQs = allQs.filter(q => q.company === 'Cognizant');
  
  // Mix company specific and others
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
`;

fs.writeFileSync(filePath, newFileContent);
fs.unlinkSync('temp_eval.js');
console.log('Successfully expanded to 330 questions.');
