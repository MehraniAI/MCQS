"""
Foundations AI — 10-Section Timed Quiz
Run:
    python -m pip install "streamlit>=1.37"
    streamlit run streamlit_section_quiz.py

All 64 original questions are retained. The two related sections
"Where the work happens" and "The two apps side by side" are combined.
Each question has a 60-second timer.
"""

import time
import streamlit as st

BANK = {'mcq': [{'section': 'The New Way of Working',
          'question': 'According to this section, what is the main change in the new apps?',
          'options': ['The apps can now do whole jobs',
                      'The apps no longer need a person to check the work',
                      'The apps are now free on every plan, for every feature',
                      'The model now writes longer and more detailed answers'],
          'correct': [0]},
         {'section': 'The New Way of Working',
          'question': 'What does "agentic" mean when people call the new apps agentic AI platforms?',
          'options': ['The AI only answers questions, but answers them very quickly',
                      'The AI needs you to approve every single word that it writes',
                      'The AI can act on its own, step by step, toward a goal you set',
                      'The AI makes the final decisions for your business by itself'],
          'correct': [2]},
         {'section': 'The New Way of Working',
          'question': 'Which name does this book use for the new Claude and ChatGPT desktop apps?',
          'options': ['AI Worker platforms',
                      'Prompt platforms',
                      'AI chat assistants',
                      'Agentic AI platforms'],
          'correct': [0]},
         {'section': 'The New Way of Working',
          'question': 'With the new apps, which skill does this section say is now most useful?',
          'options': ['Handing over work well and checking it well',
                      'Typing long prompts that list every single step',
                      'Asking clever questions that get better answers',
                      'Writing computer programs to control the AI'],
          'correct': [0]},
         {'section': 'One job, start to finish',
          'question': 'Which of these is NOT one of the four parts of a good brief?',
          'options': ['The format: the shape of the result',
                      'The steps: the order to work in',
                      'The outcome: what you want back',
                      'The context: what to work from'],
          'correct': [1]},
         {'section': 'One job, start to finish',
          'question': 'What is the "Done when" sentence?',
          'options': ['A test the worker can apply to know when to stop',
                      'A note the worker adds when it hands back the work',
                      'The date and time when the job must be finished',
                      'A list of steps the worker must follow, in order'],
          'correct': [0]},
         {'section': 'One job, start to finish',
          'question': 'Which part of a brief ends with the "Done when" sentence?',
          'options': ['The context', 'The outcome', 'The constraints', 'The format'],
          'correct': [1]},
         {'section': 'One job, start to finish',
          'question': 'In the Brightline brief, "Only suggest. Never approve or send a payment" belongs to '
                      'which part?',
          'options': ['Outcome', 'Constraints', 'Format', 'Context'],
          'correct': [1]},
         {'section': 'One job, start to finish',
          'question': 'In the Brightline brief, why are invoices with changed bank details marked "ask"?',
          'options': ['Thieves often send fake new bank details to steal payments',
                      'The policy says to pay these invoices first',
                      'Changed bank details mean the supplier has a new address',
                      'The checking program cannot read bank details'],
          'correct': [0]},
         {'section': 'One job, start to finish',
          'question': 'In the payment run, who should confirm that the invoice total is right?',
          'options': ['The AI Worker, because it already added up the invoices',
                      'The "Done when" sentence, which proves by itself the total is right',
                      'The supplier who sent the invoice, when they are asked',
                      'You, using a program you trust, like the checking program'],
          'correct': [3]},
         {'section': 'One job, start to finish',
          'question': 'What does the AI Worker hand back after the payment run?',
          'options': ['A short chat reply that says the whole job went well and is done',
                      'Only the final total amount that Brightline needs to pay this week',
                      'The payments themselves, already sent to every supplier on the list',
                      'A spreadsheet of decisions, a note on its checks, and "ask" items'],
          'correct': [3]},
         {'section': 'One job, start to finish',
          'question': 'In the Brightline example, who actually sends the payments?',
          'options': ['You, right after you check the total yourself',
                      'The supplier, who takes the money out directly',
                      'Another person, the one in charge of payments',
                      'The AI Worker, as soon as all of its checks pass'],
          'correct': [2]},
         {'section': 'One job, start to finish',
          'question': 'While the AI Worker is busy with the payment run, what can you do?',
          'options': ['Watch it, add instructions, and answer when it asks',
                      'Nothing, until it hands back the finished work',
                      'Approve each payment as the worker sends it',
                      'Only cancel the job and start it all over again'],
          'correct': [0]},
         {'section': 'One job, start to finish',
          'question': 'What is the difference between the brief and permissions?',
          'options': ['The brief is for the worker, and permissions are only for the person who pays',
                      'The brief blocks actions, while permissions only suggest what the worker should do '
                      'next',
                      'The brief says what the worker should do. Permissions decide what it is able to do',
                      'They are two names for the same thing, so it does not matter which you use'],
          'correct': [2]},
         {'section': 'Where the work happens',
          'question': "When Claude works on Anthropic's computers, where does each work session run?",
          'options': ['On a computer that keeps everything ready for your next session',
                      'On one large computer shared by many different customers',
                      'On its own temporary computer, deleted when the session ends',
                      'On your own laptop, even while the laptop lid is closed'],
          'correct': [2]},
         {'section': 'Where the work happens',
          'question': "How does ChatGPT's cloud work differ from Claude's, according to this section?",
          'options': ['It has no cloud work at all, so jobs stop when you leave',
                      'It shares one cloud computer among all of its users',
                      'It runs all of its cloud work on your own laptop instead',
                      'It may reuse the same cloud computer across tasks'],
          'correct': [3]},
         {'section': 'Where the work happens',
          'question': 'When a Claude work session ends, what is kept?',
          'options': ['Everything on the temporary computer, including installed programs',
                      'Your conversation and the files Claude saved to your account',
                      'Nothing at all, not even the conversation',
                      'Only the programs Claude installed'],
          'correct': [1]},
         {'section': 'Where the work happens',
          'question': "Can Claude's borrowed cloud computer use the files on your laptop?",
          'options': ['Yes, but only from allowed folders, while the app is open',
                      'Yes, but only the files that are open on your screen right now',
                      'No, not even when you connect a folder in the desktop app',
                      'Yes, because it copies your whole laptop when the session starts'],
          'correct': [0]},
         {'section': 'Where the work happens',
          'question': 'On a Pro, Max or Ultra plan, where does a new Claude task run, and how does it reach '
                      'your connected folder?',
          'options': ['In the cloud, reaching the folder through the desktop app while it is open',
                      'On your computer, in a virtual machine you turn on in Settings',
                      'In the cloud, with a full copy of your whole folder uploaded when the task starts',
                      'On your computer, and it keeps going after the desktop app is closed'],
          'correct': [0]},
         {'section': 'Where the work happens',
          'question': "In Panaversity's inspection on a Mac, a file in the connected folder changed while "
                      'Claude worked on a copy in the cloud. What happened when Claude tried to write its '
                      'version back?',
          'options': ["Claude's version silently replaced the edited file",
                      'The two versions were merged line by line',
                      'The write was refused, so the edit was not overwritten',
                      'Claude deleted the edited file and then wrote its own'],
          'correct': [2]},
         {'section': 'Where the work happens',
          'question': 'On a Pro plan, a task in the cloud needs one file from your connected folder. What '
                      'does Claude do?',
          'options': ['It fetches a copy of just that file into the cloud',
                      'It uploads your whole drive before the task starts',
                      'It asks you to email the file to Anthropic first',
                      'It moves the original file off your computer for good'],
          'correct': [0]},
         {'section': 'Where the work happens',
          'question': 'You want Claude to work on a folder of client contracts on your laptop. What should '
                      'you know before you connect it?',
          'options': ['The files never leave your computer, so any folder is safe to connect',
                      "Files Claude opens there are processed on Anthropic's servers, so connect only "
                      'folders you are allowed to share',
                      'Claude can see every folder on your computer once you connect one',
                      'Connecting the folder makes Claude save every result into it'],
          'correct': [1]},
         {'section': 'The two apps side by side',
          'question': 'How do you start a whole job in each app, according to this section?',
          'options': ['Claude: just ask. ChatGPT: turn on the Work switch',
                      'In both apps, you must first open the Code tab or Codex',
                      'Claude: turn on the Work switch. ChatGPT: just ask',
                      'In both apps, you must first buy a paid plan to start'],
          'correct': [0]},
         {'section': 'How the Panaversity team works',
          'question': "Why does the Panaversity team ask ChatGPT to review Claude's work?",
          'options': ["ChatGPT is newer, so its grades count more than Claude's",
                      'Claude is not allowed to grade its own work',
                      'It lets the team skip the final read by a person',
                      'A different AI often notices problems Claude missed'],
          'correct': [3]},
         {'section': 'How the Panaversity team works',
          'question': 'A draft reaches 9.5 in all three areas. Which is true?',
          'options': ['ChatGPT no longer needs to review it, so that step is skipped',
                      'The draft can now be published without a final read',
                      'It is a guide. Facts are still checked, and a person decides',
                      'It shows that the facts in the draft are correct'],
          'correct': [2]},
         {'section': 'How the Panaversity team works',
          'question': 'For the book, where does the person at step 6 do the final check?',
          'options': ['On a pull request, reading exactly which lines changed',
                      'In ChatGPT, by asking it for one final grade on the draft',
                      'In a zip file, by opening every file in it one by one',
                      "In Claude's chat, asking whether the facts are right"],
          'correct': [0]},
         {'section': 'What stays your responsibility',
          'question': 'The payment run passes every check. What does that show?',
          'options': ['Nobody needs to look at the "ask" invoices anymore',
                      'The worker may now go ahead and send the payments',
                      'It is evidence the work is done, but paying is not allowed',
                      'The brief can now be deleted, since the job is finished'],
          'correct': [2]},
         {'section': 'What stays your responsibility',
          'question': 'A brief says "Never send a payment". What actually stops the worker from paying?',
          'options': ['Permissions, such as a payment system that refuses it',
                      'The checking program, which watches every payment',
                      'The words in the brief, as long as they are clear',
                      "The worker's own good judgment about what is safe"],
          'correct': [0]},
         {'section': 'What stays your responsibility',
          'question': 'The brief stays short. Where do the full payment rules go?',
          'options': ['Inside the brief, written out in full every time',
                      'In a document the brief names, like the payment policy',
                      'Nowhere, because the worker already knows the rules',
                      "In the worker's memory from an earlier conversation"],
          'correct': [1]},
         {'section': 'What stays your responsibility',
          'question': 'The AI company updates its model. What should you do with a brief you use again and '
                      'again?',
          'options': ['Make the brief much longer, just to be safe',
                      'Test it again against its "Done when" sentence',
                      'Keep using it as it is, because a good brief stays good',
                      'Stop using it and switch to the other app instead'],
          'correct': [1]},
         {'section': 'Set up the apps',
          'question': 'You set the message box to Manual. What does Claude do?',
          'options': ['It asks you before it uses a new tool or opens a new site',
                      'It keeps working, with automated safety checks before most actions',
                      'It only answers your questions, and never takes any action at all'],
          'correct': [0]},
         {'section': 'Set up the apps',
          'question': "On Claude's free plan, what does the Claude desktop app give you?",
          'options': ['Folders, the browser and Claude Code, all with no limit at all',
                      'Claude Code only, because the desktop app is made for coding',
                      'The conversation, while folders and Claude Code need a paid plan'],
          'correct': [2]},
         {'section': 'Set up the apps',
          'question': "In ChatGPT's desktop app, you choose Ask for approval. When does it stop to ask you?",
          'options': ['Before every action, even reading a file in its folder',
                      'Never, because the folder you gave it is already approved',
                      'Before it edits files outside the folder or uses the internet'],
          'correct': [2]},
         {'section': 'Set up the apps',
          'question': 'You turn the training setting off after a month of chats. What does that change?',
          'options': ['Only the chats you send from then on are kept out of training',
                      'Every chat you ever sent is removed from past training',
                      'Nothing, because the setting works only on a brand-new account'],
          'correct': [0]},
         {'section': 'Set up the apps',
          'question': 'You use a temporary chat for one question. What still happens to that chat?',
          'options': ['It is saved to your chat history, but it is hidden from search',
                      'The company still keeps a copy for a time, such as 30 days',
                      'It adds a note to memory, so that later chats can use it'],
          'correct': [1]},
         {'section': 'Chapter 0 (The machine)',
          'question': 'When you send a message, what does the model do?',
          'options': ['It looks up the answer in a store of facts it was given',
                      'It searches the web, then reads the best page back to you',
                      'It continues the text in front of it with likely next pieces',
                      'It checks its answer against what it learned, then replies'],
          'correct': [2]},
         {'section': 'Chapter 0 (The machine)',
          'question': 'What are the only two things a model works from when it writes a reply?',
          'options': ['A live search of the web, and the policy files of your company',
                      "What it learned in training, and this reply's context window",
                      "Its notes from every chat you have had, and today's news reports",
                      'A database of checked facts, and the rules its users agreed on'],
          'correct': [1]},
         {'section': 'Chapter 0 (The machine)',
          'question': "You correct a model, and it replies 'You're right.' What has changed?",
          'options': ['Its weights, so every later chat you open will use your correction',
                      "Its knowledge cutoff, which moves forward to today's date",
                      'Its memory of you, which it now keeps in its own weights',
                      "Nothing inside it. The correction now sits in this chat's window"],
          'correct': [3]},
         {'section': 'Chapter 0 (The machine)',
          'question': "What is a model's knowledge cutoff?",
          'options': ['The date its training text stops. It learned nothing later',
                      'The point in a long chat where the model stops reading your text',
                      'The limit on how many questions a free plan answers in a day',
                      'The date the AI vendor stops answering questions about a model'],
          'correct': [0]},
         {'section': 'Chapter 0 (The machine)',
          'question': 'A chat greets you by name a week after you told it. What did the remembering?',
          'options': ['The model, which learned your name in its weights last week',
                      'The knowledge cutoff, which now covers what you said last week',
                      'The app, which put your old text or a note back in the window',
                      'Nothing did. The model guessed your name from how you write'],
          'correct': [2]},
         {'section': 'Chapter 0 (The machine)',
          'question': "With nothing about Brightline in the window, a model gives Brightline's approval "
                      'limit. Where did it come from?',
          'options': ['From what the model learned in training about other companies',
                      "From Brightline's policy, which the model found and read",
                      'From a memory note that the model wrote down about Brightline',
                      'From the controller, whose approval the model asked for first'],
          'correct': [0]},
         {'section': 'Chapter 0 (The machine)',
          'question': 'What is a hallucination?',
          'options': ['A reply that is slow because the model is busy',
                      'An answer the model refuses to give at all',
                      'A true answer written in an unusual style',
                      'Invented or false content presented as fact'],
          'correct': [3]},
         {'section': 'Chapter 0 (The machine)',
          'question': 'The model names a Brightline document that was never in its window. What does that '
                      'show?',
          'options': ['The document exists, because the model only names real sources',
                      'It is invented. Nothing inside the model checked the citation',
                      'The model read the document in a search it did not mention',
                      'The model learned the document in training from Brightline itself'],
          'correct': [1]},
         {'section': 'Chapter 0 (The machine)',
          'question': "Why are a model's weights kept frozen once training ends? Choose two.",
          'options': ["It is a fault in today's models, and no AI vendor has fixed it yet",
                      'A frozen model is tested once, then behaves the same way for millions',
                      'A model that changed with every chat could drift, or be pushed off course',
                      'The app keeps no copy of your chats, so the model has nothing to learn from'],
          'correct': [1, 2]},
         {'section': 'Why it behaves the way it does',
          'question': 'What does a model actually read when you send it text?',
          'options': ['Single letters, one after another',
                      'Whole pages, one page at a time',
                      'Sentences, each read as one unit',
                      'Tokens, which are pieces of words'],
          'correct': [3]},
         {'section': 'Why it behaves the way it does',
          'question': "Why can a model miscount the r's in 'strawberry' until it spells the word out?",
          'options': ['It sees tokens. Spelling puts each letter in as its own piece',
                      'It has never seen the word, because the word was not in its training',
                      'It counts too fast, and spelling the word slows it down',
                      'It checks its count twice, and the second check is right'],
          'correct': [0]},
         {'section': 'Why it behaves the way it does',
          'question': "Why try the letter count on a word you invent, as well as on 'strawberry'?",
          'options': ['Invented words are shorter, so they fit better in the window',
                      'The model reads invented words letter by letter, like a person',
                      'The model may know the famous answer by heart from training',
                      "A new word changes the model's weights, so it learns to count"],
          'correct': [2]},
         {'section': 'Why it behaves the way it does',
          'question': 'Which of these can the model use when it writes its next reply?',
          'options': ["Last week's chat, which the app did not put back in",
                      "A memory note that the app put into this reply's window",
                      'A file on your computer that you never attached to a chat',
                      'The policy in a company folder that nobody has opened yet'],
          'correct': [1]},
         {'section': 'Why it behaves the way it does',
          'question': 'You attached the policy in one chat. Why does a new chat answer as if it never saw '
                      'it?',
          'options': ['The model forgot the policy because the chat was too long',
                      'The model refuses to reuse a file that you gave it in another chat',
                      "The policy was removed from the model's weights overnight",
                      "The policy sits in the old chat's history, not in the new window"],
          'correct': [3]},
         {'section': 'Why it behaves the way it does',
          'question': "You ask, 'Isn't the approval limit $10,000?' Why might the model agree?",
          'options': ['Your question put $10,000 in the window, and it tends to agree',
                      "Its training text holds Brightline's policy, which says $10,000",
                      'It checked the policy and found that $10,000 is correct',
                      'It always repeats the first number that it learned in training'],
          'correct': [0]},
         {'section': 'Why it behaves the way it does',
          'question': 'An answer sounds calm and certain. What does that tell you about where it came from?',
          'options': ['That the fact was in the context window when it answered',
                      'Nothing. A trained, sure style is used for every answer',
                      'That the model checked the answer against its training',
                      'That the answer came from a source that it looked up'],
          'correct': [1]},
         {'section': 'Why it behaves the way it does',
          'question': 'A model wrote a clear summary of a long policy. Can you now trust it with a short, '
                      'easy count?',
          'options': ['Yes. A model that handles hard tasks can always do easy ones',
                      'Yes, as long as the count is shorter than the summary was',
                      'No. Its skill is uneven, so the easy task needs a test too',
                      'No. It can only do one task in each chat, so open a new one'],
          'correct': [2]},
         {'section': 'From predictor to worker',
          'question': "A model 'searches the web'. Who actually runs the search?",
          'options': ['The app runs it, then puts the result into the window',
                      'The model runs it inside its own weights, then it answers you',
                      'You run it, and the model reads your screen as you go',
                      'The AI vendor runs it for you after the chat has ended'],
          'correct': [0]},
         {'section': 'From predictor to worker',
          'question': 'What does a tool add to the two things the model works from?',
          'options': ['A third source that checks every answer before you see it',
                      'New weights, so that the model learns from every search it runs',
                      'A link to the training text, so it can quote it directly',
                      'No third source. It brings more of the world into the window'],
          'correct': [3]},
         {'section': 'From predictor to worker',
          'question': "In this book's words, what is an agent?",
          'options': ['A model that checks its own work',
                      'A model in a loop with tools',
                      'A chat that remembers you',
                      'A program with fixed steps to follow'],
          'correct': [1]},
         {'section': 'From predictor to worker',
          'question': "In Part I, an agent 'plans, acts, checks the result and acts again'. What is the "
                      'check?',
          'options': ['A second part inside the model that tests each answer for truth',
                      'A review of the answer by the AI vendor before you see it',
                      "Reading the tool's result, which comes from outside the model",
                      'The model comparing its answer with the policy in its weights'],
          'correct': [2]},
         {'section': 'From predictor to worker',
          'question': 'In the predict, act, observe loop, what happens at the observe step?',
          'options': ["The tool's result goes into the window for the next step",
                      'The model watches you work and copies what you do next',
                      'The AI vendor checks the step and approves the next one',
                      'The model updates its weights with what it just learned'],
          'correct': [0]},
         {'section': 'From predictor to worker',
          'question': "What is a model's thinking?",
          'options': ['A check that tests the answer against the world before it goes out',
                      'A search of its training data for the exact right fact',
                      'More predicted text, written in the window before the answer',
                      'A pause while a person at the AI vendor reviews it'],
          'correct': [2]},
         {'section': 'From predictor to worker',
          'question': 'What does raising the effort setting change?',
          'options': ['Which sources the model is allowed to use for its answer',
                      'Whether the model checks its answer against the world',
                      'How much of your chat the model keeps in its weights',
                      'How much working the model writes before it answers you'],
          'correct': [3]},
         {'section': 'From predictor to worker',
          'question': 'A long, careful chain of working ends in a sure answer. Has anything checked it?',
          'options': ['Yes. A long chain of working always catches its own mistakes',
                      'No. Its working uses the same prediction that can be wrong',
                      'Yes, because thinking adds a checker that tests each step',
                      'No, because thinking is turned off whenever answers are long'],
          'correct': [1]},
         {'section': 'From predictor to worker',
          'question': 'Sam adds a plugin to his AI app. It holds a sales-report skill and a connector to his '
                      "team's shared drive. Which statements are true? Choose two.",
          'options': ['The connector reaches only what Sam allows on the drive',
                      'The model runs the skill and the connector by itself',
                      'What the connector fetches is checked before the model reads it',
                      "The app runs the work on a machine, such as one in the AI vendor's cloud"],
          'correct': [0, 3]},
         {'section': 'The Architecture',
          'question': 'In this section, what does the label Inferred mean?',
          'options': ['Something seen directly in the Claude session examined',
                      "Something stated in Anthropic's or OpenAI's documentation",
                      'Our conclusion, which the vendor does not state',
                      'Something not visible in a session and not documented'],
          'correct': [2]},
         {'section': 'The Architecture',
          'question': 'In a cloud Claude session, which path does a request take?',
          'options': ['UI, then Anthropic backend, then harness, then model',
                      'UI, then model, then harness, then Anthropic backend',
                      'UI, then a harness on your laptop, then model, then backend',
                      'UI, then model directly, with no harness in between'],
          'correct': [0]},
         {'section': 'The Architecture',
          'question': 'What is the harness?',
          'options': ['The stateless service that reads the context and returns text or a tool call',
                      'The isolated place where the tool calls actually run',
                      'The identity that a worker acts under in a business',
                      'The agent loop that builds context and runs tools'],
          'correct': [3]}],
 'cards': [{'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A coworker says: "An AI Worker is only a chatbot that gives better answers." What '
                        'difference is he missing?',
            'answer': 'Chatbots are prompted. An AI Worker holds a role. You assign, govern and manage it, '
                      'much like anyone who holds a role on your team.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A friend says: "I hand my AI a new task each morning, so I already manage an AI '
                        'Worker." Which step does that describe?',
            'answer': 'The agent step. Agents are delegated tasks. What people hand to an AI Worker is a '
                      'role, not a task.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'The five horizons figure is read from the bottom up, and Horizon 0 is at the '
                        'bottom. Why is Horizon 0 not where you start?',
            'answer': 'The first edition covered Horizon 0, the foundation, and this book keeps its '
                      'principles. You start at Horizon 1, the AI Worker era.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A reader sees the dates 2028 to 2032 beside the AI Workforce era and decides Part V '
                        'can wait until 2028. What two things on the page go against her plan?',
            'answer': 'The dates are indicative, which means they are not exact. The horizons also overlap, '
                      'so Parts V to VII, still to come, will prepare you for Horizons 2 and 3 before they '
                      'arrive.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A manager tells her staff: "This book says an autonomous economy is coming." What '
                        'is wrong with her claim?',
            'answer': 'The Autonomous Economy is Horizon 4. The future horizons are forecasts, and Horizon 4 '
                      'is only a possible future.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A bakery owner has just put her first AI Worker to work. She cannot tell whether '
                        'its output is right. Which parts of the book are for her?',
            'answer': 'Parts I to V. Verifiable output is part of the Horizon 1 challenge, with governed '
                      'knowledge and clear authority. This book begins there.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A student has prompted a chatbot for homework help all year. She says: "So I am '
                        'already in Horizon 0." Is she right?',
            'answer': 'No. Chatbots are prompted, and that step comes before the AI Agent era. Horizon 0 is '
                      'the AI Agent era, where agents are delegated tasks.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A brochure says: "Today you can manage an AI Worker and compose an AI Workforce." '
                        'How much of that claim does the page support?',
            'answer': 'Only the first half. AI Workers belong to Horizon 1, which is now. AI Workforces '
                      'belong to Horizon 2, which is next, and the future horizons are forecasts.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'A company owner wants to coordinate an AI Workforce right away. A president wants '
                        'her country to export AI work right away. What must come first for both, according '
                        'to the page?',
            'answer': 'Managing one AI Worker well. It is the foundation for coordinating a workforce. A '
                      'country needs people and companies with these skills first.'},
           {'section': 'The Five Horizons: From Agent to Autonomous Economy',
            'question': 'Imagine Horizon 4. One AI Workforce manages another, and a costly mistake happens. '
                        'A reporter writes: "The workforces manage themselves, so no one is accountable." '
                        'How does the page answer the reporter?',
            'answer': 'The reporter is wrong. Even there, workforces manage workforces within human-set '
                      'goals, budgets and limits. Across every horizon, humans set purpose, define '
                      'authority, and remain accountable.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'The same Monday invoice work can be done three ways. What is her job in each?',
            'answer': 'With a chatbot, she does the work. With a delegated task, she checks each run. With a '
                      'standing responsibility, she manages the worker.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is the unit of interaction?',
            'answer': 'The thing a person hands to the machine. That unit has grown at each step.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What does the ladder of interaction say?',
            'answer': 'Search engines are queried. Chatbots are prompted. Agents are delegated tasks. AI '
                      'Workers are managed.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is the operating rule?',
            'answer': 'Humans define intent. AI Workers execute. Humans verify outcomes.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is the governance rule?',
            'answer': 'KSoR, the Knowledge System of Record, governs what an AI Worker may know. DSoR, the '
                      'Data System of Record, governs what it may do. SSoR, the State System of Record, '
                      'tracks where the work stands.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is the economic rule?',
            'answer': 'Do not compete with AI for tasks AI can do. Build, deploy, govern and manage the AI '
                      'Workers that do them.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is the ownership rule?',
            'answer': 'The platforms are rented. The knowledge and the controls are yours.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is an AI Worker, in plain words?',
            'answer': 'An AI that holds a job. It has rules, the records and tools it may use, and limits on '
                      'what it may do. A person checks its work.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'How is an agent different from an AI Worker?',
            'answer': 'An agent carries out one task, and an AI Worker holds a role. You brief a contractor '
                      'for one job. You manage a colleague who handles the same work every week.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What is an AI Workforce?',
            'answer': 'Several AI Workers composed under human management.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What does 10-80-10 mean?',
            'answer': 'The human defines the first 10 percent, the worker does the middle 80, and the human '
                      'verifies the last 10.'},
           {'section': 'The Text Box That Became a Worker',
            'question': 'What are the two halves of trust?',
            'answer': 'Trust in the person: evidence of skill from another source, such as certification, a '
                      'portfolio of evaluated work and client references. Trust in the worker: governance, '
                      'through KSoR, DSoR and SSoR.'},
           {'section': 'How to Use This Book',
            'question': 'Where does every reader start?',
            'answer': 'With Claude and ChatGPT 2.0, the first section in the sidebar.'},
           {'section': 'How to Use This Book',
            'question': 'Why does the book give no reading or lab time?',
            'answer': "A stage takes as long as your own work does. The book gives each stage's size "
                      'instead, and a lab can take several sittings, which a free plan can spread over '
                      'days.'},
           {'section': 'How to Use This Book',
            'question': 'On every route except the leader route, what is your first credential?',
            'answer': "PCAO-F, Panaversity's Associate certification. Appendix C describes its two exams, "
                      'and the roadmaps show every later exam.'},
           {'section': 'How to Use This Book',
            'question': 'Which route should you start with if you are not sure?',
            'answer': 'The everyday professional route. Its reading, Parts I and II, is part of every other '
                      'route except the leader route, so none of it is lost if you switch.'},
           {'section': 'How to Use This Book',
            'question': 'What are the three journeys?',
            'answer': 'Capability, certification and economic.'},
           {'section': 'How to Use This Book',
            'question': 'What does the "You are here" panel show?',
            'answer': 'Your position on all three journeys. Every part opens with one.'},
           {'section': 'How to Use This Book',
            'question': 'In Parts III to V, what four things can a chapter ask of a domain expert?',
            'answer': 'Read it in full, read the summary, skip it if you like, or co-build it.'},
           {'section': 'How to Use This Book',
            'question': 'What does a Co-build chapter ask of a domain expert?',
            'answer': 'Supply the official rules, examples, edge cases and approval criteria while a builder '
                      'implements.'},
           {'section': 'How to Use This Book',
            'question': 'What are the seven steps of every technical topic?',
            'answer': 'Principle, Anthropic, OpenAI, open source, comparison, invariant and lab.'},
           {'section': 'How to Use This Book',
            'question': 'Which part of each topic lasts, and which is a snapshot?',
            'answer': 'The principle and the invariant are the lasting part. The dated boxes are a snapshot. '
                      'Products change every month. Principles change far more slowly.'},
           {'section': 'How to Use This Book',
            'question': 'Where inside the book do you prepare for PCAO-F or CCAO-F?',
            'answer': 'In Appendix C. It gives the route to each exam, and a sample exam the size of each '
                      'PCAO-F exam.'},
           {'section': 'How to Use This Book',
            'question': 'If Zia Tutor AI and the book ever disagree, which is the authority?',
            'answer': 'The book.'},
           {'section': 'How to Use This Book',
            'question': 'When does a concept with the tutor close?',
            'answer': 'When you answer about four multiple-choice questions with at most one miss.'},
           {'section': 'How to Use This Book',
            'question': "What are the book's four reader routes?",
            'answer': 'Everyday professional or manager, builder or engineer, domain expert or founder, and '
                      'enterprise or national leader.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'In what order do the PCxx exams come on the builder route?',
            'answer': 'PCAO-F first. Then PCDV-F, which closes Part III, and PCDV-P, which closes Part IV. '
                      'Then PCAR-F, in Part V, and the internship. PCAR-P closes Part V, beyond the gate.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'Do you have to study with Panaversity to take PCAO-F and PCAR-F?',
            'answer': 'No. You do not have to study with Panaversity to take these exams.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'What qualifies you for the FDE Internship Program?',
            'answer': 'Passing PCAO-F and PCAR-F.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'Do you have to take the Anthropic exams?',
            'answer': 'No, they are optional. Anthropic offers them only to people who work at organizations '
                      'in the Claude Partner Network. If you do not enter the internship, you need to work '
                      'at a member organization.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'What does each PCxx exam cover?',
            'answer': 'The Anthropic blueprint, which is everything the official exam guide covers, and '
                      "current practice on both Anthropic's and OpenAI's products. PCDV-F and PCDV-P are the "
                      'exceptions: their questions stay on Claude, like CCDV-F and CCDV-P.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'How is a PCxx exam marked?',
            'answer': 'Each PCxx exam gives one overall result. It is not marked in two halves, though it '
                      'covers the Anthropic blueprint and current practice. PCAO-F has two such exams, which '
                      'Appendix C describes.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'A builder passes PCDV-F but has no plugin. Is milestone B reached?',
            'answer': 'No. The exam is done, but the milestone is not. Milestone B needs a plugin, a '
                      'connector, a hosted agent and a self-hosted runtime, built on Claude and then rebuilt '
                      'on OpenAI and open source.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'Are certifications the product?',
            'answer': 'No. Certifications are milestones, not the product. The product is a portfolio a '
                      'stranger can check.'},
           {'section': 'Certification and Portfolio Roadmaps',
            'question': 'How far does each route go on the certification map?',
            'answer': 'On the leader route, you take no exam. On the everyday professional and domain-expert '
                      'routes, you earn one certification, PCAO-F. On the builder route, you go on to the '
                      'two Developer exams, PCDV-F after Part III and PCDV-P after Part IV. Then you take '
                      'the Architect exam, PCAR-F, in Part V, and then you enter the internship.'}]}

# -------------------------------------------------------------------
# Quiz configuration
# -------------------------------------------------------------------

SECONDS_PER_QUESTION = 60

# Combine the two closely related sections without removing questions.
SECTION_ORDER = [
    "The New Way of Working",
    "One job, start to finish",
    "Where the work happens & the two apps side by side",
    "How the Panaversity team works",
    "What stays your responsibility",
    "Set up the apps",
    "Chapter 0 (The machine)",
    "Why it behaves the way it does",
    "From predictor to worker",
    "The Architecture",
]

SECTION_SOURCE_NAMES = {
    "The New Way of Working": ["The New Way of Working"],
    "One job, start to finish": ["One job, start to finish"],
    "Where the work happens & the two apps side by side": [
        "Where the work happens",
        "The two apps side by side",
    ],
    "How the Panaversity team works": ["How the Panaversity team works"],
    "What stays your responsibility": ["What stays your responsibility"],
    "Set up the apps": ["Set up the apps"],
    "Chapter 0 (The machine)": ["Chapter 0 (The machine)"],
    "Why it behaves the way it does": ["Why it behaves the way it does"],
    "From predictor to worker": ["From predictor to worker"],
    "The Architecture": ["The Architecture"],
}

def build_sections():
    sections = []
    for display_name in SECTION_ORDER:
        source_names = SECTION_SOURCE_NAMES[display_name]
        questions = [
            q for q in BANK["mcq"]
            if q["section"] in source_names
        ]
        sections.append({"name": display_name, "questions": questions})
    return sections

SECTIONS = build_sections()
TOTAL_QUESTIONS = sum(len(section["questions"]) for section in SECTIONS)

# -------------------------------------------------------------------
# Page styling
# -------------------------------------------------------------------

st.set_page_config(
    page_title="Foundations AI | Timed Challenge",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background:
      radial-gradient(circle at 12% 8%, rgba(34, 211, 238, .12), transparent 27%),
      radial-gradient(circle at 88% 15%, rgba(139, 92, 246, .15), transparent 25%),
      linear-gradient(135deg, #07111f 0%, #101b31 55%, #0b1324 100%);
    color: #edf4ff;
}
.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, p, label, .stMarkdown {
    color: #edf4ff;
}
.hero {
    padding: 2rem 2.2rem;
    border: 1px solid rgba(148, 163, 184, .25);
    border-radius: 24px;
    background: linear-gradient(120deg, rgba(15, 31, 55, .96), rgba(34, 48, 83, .88));
    box-shadow: 0 18px 55px rgba(0,0,0,.25);
    margin-bottom: 1.4rem;
}
.hero-kicker {
    color: #67e8f9;
    font-size: .78rem;
    font-weight: 800;
    letter-spacing: .16em;
    text-transform: uppercase;
}
.hero-title {
    font-size: clamp(2rem, 5vw, 3.3rem);
    font-weight: 800;
    line-height: 1.08;
    margin: .45rem 0 .7rem 0;
    color: #ffffff;
}
.hero-sub {
    color: #c3d1e7;
    font-size: 1.02rem;
    max-width: 760px;
}
.panel {
    border: 1px solid rgba(148, 163, 184, .22);
    border-radius: 20px;
    padding: 1.35rem 1.5rem;
    background: rgba(15, 27, 48, .88);
    box-shadow: 0 12px 35px rgba(0,0,0,.18);
    margin: .8rem 0 1rem 0;
}
.question-number {
    color: #67e8f9;
    font-size: .82rem;
    font-weight: 800;
    letter-spacing: .12em;
    text-transform: uppercase;
}
.question-text {
    color: #ffffff;
    font-size: clamp(1.15rem, 2.4vw, 1.55rem);
    font-weight: 700;
    line-height: 1.5;
    margin-top: .55rem;
}
.small-muted {
    color: #a9bad2;
    font-size: .9rem;
}
.metric {
    background: rgba(30, 48, 76, .8);
    border: 1px solid rgba(148, 163, 184, .18);
    border-radius: 16px;
    padding: 1rem;
    text-align: center;
}
.metric-value {
    font-size: 1.8rem;
    font-weight: 800;
    color: #67e8f9;
}
.metric-label {
    color: #b8c7dc;
    font-size: .82rem;
}
.timer {
    background: rgba(8, 47, 73, .65);
    border: 1px solid rgba(103, 232, 249, .35);
    border-radius: 14px;
    padding: .75rem 1rem;
    color: #a5f3fc;
    font-weight: 800;
    text-align: center;
    font-size: 1.1rem;
}
div.stButton > button {
    border-radius: 12px;
    min-height: 2.8rem;
    font-weight: 700;
    border: 1px solid rgba(103, 232, 249, .35);
}
div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #0891b2, #6366f1);
    color: white;
    border: 0;
}
div[data-testid="stRadio"] label,
div[data-testid="stMultiSelect"] label {
    color: #edf4ff !important;
}
div[data-testid="stRadio"] > div {
    gap: .45rem;
}
div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #22d3ee, #818cf8);
}
section[data-testid="stSidebar"] {
    background: rgba(7, 17, 31, .96);
    border-right: 1px solid rgba(148, 163, 184, .18);
}
section[data-testid="stSidebar"] * {
    color: #e5eefb;
}
div[data-testid="stAlert"] {
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------
# Session state and helpers
# -------------------------------------------------------------------

DEFAULTS = {
    "page": "welcome",
    "section_index": 0,
    "question_index": 0,
    "section_answers": [],
    "section_results": [],
    "deadline": None,
}
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value

def current_section():
    return SECTIONS[st.session_state.section_index]

def current_question():
    return current_section()["questions"][st.session_state.question_index]

def normalize_answer(answer):
    if answer is None:
        return []
    if isinstance(answer, str):
        return [answer]
    return list(answer)

def is_correct(question, chosen_labels):
    correct_indexes = question["correct"]
    correct_labels = [question["options"][i] for i in correct_indexes]
    return set(chosen_labels) == set(correct_labels)

def ensure_deadline():
    if st.session_state.deadline is None:
        st.session_state.deadline = time.time() + SECONDS_PER_QUESTION

def save_current_answer(timed_out=False):
    section = current_section()
    question = current_question()
    answer_key = f"answer_{st.session_state.section_index}_{st.session_state.question_index}"
    chosen = normalize_answer(st.session_state.get(answer_key))
    correct = is_correct(question, chosen)
    elapsed = max(0, SECONDS_PER_QUESTION - max(0, st.session_state.deadline - time.time()))

    st.session_state.section_answers.append({
        "question": question["question"],
        "options": question["options"],
        "correct_indexes": question["correct"],
        "chosen": chosen,
        "correct": correct,
        "timed_out": timed_out,
        "elapsed": round(elapsed),
    })

    st.session_state.deadline = None

    if st.session_state.question_index + 1 < len(section["questions"]):
        st.session_state.question_index += 1
    else:
        finish_section()

def finish_section():
    section = current_section()
    answers = st.session_state.section_answers
    score = sum(1 for item in answers if item["correct"])
    st.session_state.section_results.append({
        "name": section["name"],
        "score": score,
        "total": len(section["questions"]),
        "answers": answers.copy(),
    })
    st.session_state.page = "section_result"
    st.session_state.section_answers = []
    st.session_state.question_index = 0
    st.session_state.deadline = None

def start_quiz():
    st.session_state.page = "quiz"
    st.session_state.section_index = 0
    st.session_state.question_index = 0
    st.session_state.section_answers = []
    st.session_state.section_results = []
    st.session_state.deadline = None

def next_section():
    st.session_state.section_index += 1
    st.session_state.question_index = 0
    st.session_state.section_answers = []
    st.session_state.deadline = None
    st.session_state.page = "quiz"

def all_results():
    st.session_state.page = "all_results"

def render_hero(kicker, title, subtitle):
    st.markdown(
        f'<div class="hero"><div class="hero-kicker">{kicker}</div>'
        f'<div class="hero-title">{title}</div>'
        f'<div class="hero-sub">{subtitle}</div></div>',
        unsafe_allow_html=True,
    )

def render_metric(value, label):
    st.markdown(
        f'<div class="metric"><div class="metric-value">{value}</div>'
        f'<div class="metric-label">{label}</div></div>',
        unsafe_allow_html=True,
    )

# -------------------------------------------------------------------
# Sidebar
# -------------------------------------------------------------------

with st.sidebar:
    st.markdown("## 🤖 Foundations AI")
    st.caption("Timed knowledge challenge")
    st.divider()
    st.markdown(f"**Sections:** {len(SECTIONS)}")
    st.markdown(f"**Questions:** {TOTAL_QUESTIONS}")
    st.markdown(f"**Time per question:** {SECONDS_PER_QUESTION} seconds")
    st.divider()
    if st.session_state.page in ("quiz", "section_result", "all_results"):
        completed = len(st.session_state.section_results)
        st.markdown("### Your progress")
        st.progress(completed / len(SECTIONS))
        st.caption(f"{completed} of {len(SECTIONS)} sections completed")
        for i, section in enumerate(SECTIONS):
            mark = "✓" if i < completed else ("▶" if i == st.session_state.section_index else "•")
            st.markdown(f"{mark} {section['name']}")

# -------------------------------------------------------------------
# Welcome page
# -------------------------------------------------------------------

if st.session_state.page == "welcome":
    render_hero(
        "THE FOUNDATIONS AI CHALLENGE",
        "Think clearly. Work smart.",
        "A section-by-section assessment built from your uploaded question bank. "
        "Complete each section to unlock the next one, then review your overall result.",
    )
    col1, col2, col3 = st.columns(3)
    with col1:
        render_metric(len(SECTIONS), "Sections")
    with col2:
        render_metric(TOTAL_QUESTIONS, "Original questions retained")
    with col3:
        render_metric(f"{SECONDS_PER_QUESTION}s", "Per question")
    st.markdown("")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("### 🚀 Before you begin")
    st.markdown(
        "- Questions are presented one at a time.\n"
        "- You have **60 seconds** for each question.\n"
        "- Some questions may require selecting more than one answer.\n"
        "- When the timer reaches zero, the question is submitted automatically.\n"
        "- Your section score appears when that section is finished.\n"
        "- The next section unlocks after you view the section result."
    )
    st.markdown(
        "**Section combination:** “Where the work happens” and "
        "“The two apps side by side” are grouped together because they cover "
        "closely related material. No questions have been removed."
    )
    st.markdown("</div>", unsafe_allow_html=True)
    if st.button("Start the quiz", type="primary", use_container_width=True):
        start_quiz()
        st.rerun()

# -------------------------------------------------------------------
# Quiz page
# -------------------------------------------------------------------

elif st.session_state.page == "quiz":
    section = current_section()
    question = current_question()
    ensure_deadline()

    section_no = st.session_state.section_index + 1
    q_no = st.session_state.question_index + 1
    section_total = len(section["questions"])
    total_done_before = sum(len(r["answers"]) for r in st.session_state.section_results)
    total_done_before += len(st.session_state.section_answers)
    overall_progress = total_done_before / TOTAL_QUESTIONS

    render_hero(
        f"SECTION {section_no} OF {len(SECTIONS)}",
        section["name"],
        f"Question {q_no} of {section_total} · Take your time, but watch the clock.",
    )
    st.progress(q_no / section_total, text=f"Section progress: {q_no}/{section_total}")
    st.progress(overall_progress, text=f"Overall progress: {total_done_before}/{TOTAL_QUESTIONS}")

    # The fragment refreshes the countdown every second without an extra package.
    @st.fragment(run_every=1)
    def live_timer():
        remaining = max(0, int(st.session_state.deadline - time.time() + 0.999))
        st.markdown(
            f'<div class="timer">⏱️ Time remaining: {remaining:02d} seconds</div>',
            unsafe_allow_html=True,
        )
        if remaining <= 0:
            save_current_answer(timed_out=True)
            st.rerun()

    live_timer()

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="question-number">QUESTION {q_no:02d}</div>'
        f'<div class="question-text">{question["question"]}</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="small-muted">Choose the answer that best matches the question.</div>',
                unsafe_allow_html=True)

    widget_key = f"answer_{st.session_state.section_index}_{st.session_state.question_index}"
    if len(question["correct"]) > 1:
        st.caption("Select all correct answers.")
        st.multiselect(
            "Your answer",
            question["options"],
            key=widget_key,
            placeholder="Choose one or more options",
        )
    else:
        st.radio(
            "Your answer",
            question["options"],
            index=None,
            key=widget_key,
        )
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Submit answer", type="primary", use_container_width=True):
        save_current_answer(timed_out=False)
        st.rerun()

# -------------------------------------------------------------------
# Per-section result page
# -------------------------------------------------------------------

elif st.session_state.page == "section_result":
    result = st.session_state.section_results[-1]
    pct = round((result["score"] / result["total"]) * 100) if result["total"] else 0
    render_hero(
        f"SECTION {len(st.session_state.section_results)} COMPLETED",
        "Section result",
        result["name"],
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        render_metric(f'{result["score"]}/{result["total"]}', "Correct answers")
    with c2:
        render_metric(f"{pct}%", "Section score")
    with c3:
        render_metric(result["total"] - result["score"], "Incorrect / timed out")

    if pct >= 80:
        st.success("Excellent work. Keep that momentum going!")
    elif pct >= 60:
        st.info("Good progress. Review the missed questions and keep going.")
    else:
        st.warning("Use the review below to strengthen these topics before continuing.")

    with st.expander("Review this section's answers", expanded=True):
        for i, item in enumerate(result["answers"], start=1):
            st.markdown(f"**{i}. {item['question']}**")
            correct_labels = [item["options"][n] for n in item["correct_indexes"]]
            if item["correct"]:
                st.markdown("🟢 **Your answer:** " + ", ".join(item["chosen"]))
            else:
                your_answer = ", ".join(item["chosen"]) if item["chosen"] else "No answer submitted"
                st.markdown("🔴 **Your answer:** " + your_answer)
                st.markdown("**Correct answer:** " + ", ".join(correct_labels))
            if item["timed_out"]:
                st.caption("Time expired for this question.")
            st.divider()

    if len(st.session_state.section_results) < len(SECTIONS):
        next_name = SECTIONS[len(st.session_state.section_results)]["name"]
        st.markdown(f"### Next up: {next_name}")
        if st.button("Continue to next section", type="primary", use_container_width=True):
            next_section()
            st.rerun()
    else:
        st.markdown("### 🎉 All 10 sections are complete!")
        st.write("Your final combined score is ready.")
        if st.button("View all sections result", type="primary", use_container_width=True):
            all_results()
            st.rerun()

# -------------------------------------------------------------------
# Final all-sections result page
# -------------------------------------------------------------------

elif st.session_state.page == "all_results":
    results = st.session_state.section_results
    total_correct = sum(r["score"] for r in results)
    total_questions = sum(r["total"] for r in results)
    percentage = round((total_correct / total_questions) * 100) if total_questions else 0

    render_hero(
        "FINAL SCORECARD",
        "All Sections Result",
        "Your complete performance across all 10 sections.",
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        render_metric(f"{total_correct}/{total_questions}", "Total correct")
    with c2:
        render_metric(f"{percentage}%", "Overall score")
    with c3:
        render_metric(f"{len(results)}/{len(SECTIONS)}", "Sections completed")

    if percentage >= 90:
        st.success("Outstanding result — you have mastered most of this question bank.")
    elif percentage >= 75:
        st.success("Strong result. A little revision can make it even better.")
    elif percentage >= 50:
        st.info("Solid effort. Review the weaker sections and practise again.")
    else:
        st.warning("Keep practising. Your section-by-section review shows what to work on.")

    st.markdown("## Section-by-section breakdown")
    for i, result in enumerate(results, start=1):
        pct = round((result["score"] / result["total"]) * 100) if result["total"] else 0
        with st.expander(f"{i}. {result['name']} — {result['score']}/{result['total']} ({pct}%)"):
            st.progress(pct / 100)
            for q_no, item in enumerate(result["answers"], start=1):
                st.markdown(f"**{q_no}. {item['question']}**")
                correct_labels = [item["options"][n] for n in item["correct_indexes"]]
                if item["correct"]:
                    st.markdown("🟢 " + ", ".join(item["chosen"]))
                else:
                    chosen = ", ".join(item["chosen"]) if item["chosen"] else "No answer"
                    st.markdown(f"🔴 Your answer: {chosen}")
                    st.markdown("**Correct:** " + ", ".join(correct_labels))
                st.divider()

    st.markdown("## Final performance")
    st.progress(percentage / 100, text=f"Overall accuracy: {percentage}%")
    if st.button("Restart the complete quiz", type="primary", use_container_width=True):
        start_quiz()
        st.rerun()

# -------------------------------------------------------------------
# Safety checks for the question bank configuration
# -------------------------------------------------------------------

if len(SECTIONS) != 10:
    st.error(f"Configuration error: expected 10 sections, found {len(SECTIONS)}.")
if TOTAL_QUESTIONS != len(BANK["mcq"]):
    st.error("Question-bank check failed: one or more questions are missing.")
