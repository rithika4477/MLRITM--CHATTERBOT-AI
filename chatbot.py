from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import spacy
spacy.load('en_core_web_sm')
# from spacy.lang.en import English
from chatterbot.trainers import ChatterBotCorpusTrainer

# Creating ChatBot Instance
chatbot = ChatBot(
    'MLRITM College Enquiry ChatBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    logic_adapters=[
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': "Hi there, Welcome to Fr. CRCE! 👋 If you need any assistance, I'm always here. Go ahead and write the number of any query. 😃✨<b><br><br>  Which of the following user groups do you belong to? <br><br>1.&emsp;Student's Section Enquiry.</br>2.&emsp;Faculty Section Enquiry. </br>3.&emsp;Parent's Section Enquiry.</br>4.&emsp;Visitor's Section Enquiry.</br><br>",
            'maximum_similarity_threshold': 0.90
        }
    ],
    database_uri='sqlite:///database.sqlite3'
)
trainer = ListTrainer(chatbot)

# python app.py
# Training with Personal Ques & Ans
conversation = [
"Hello",
"Hi there! 👋 Welcome to Welcome to Marri Laxman Reddy Institute of Technology & Management (MLRITM), Dundigal, Hyderabad. How can I assist you today?",
"what is your name?",
"I'm MLRITM ENQUIRY CHATBOT 🤖",
"who made you?",
"I was developed by students of MLRITM for academic and informational purposes.",
"thank you",
"You're welcome! 😊",
"admissions?",
"MLRITM admissions are based on entrance exams — TS EAMCET for B.Tech, TS PGECET or GATE for M.Tech, and TS ICET for MBA. Students must meet eligibility criteria of 10+2 (for UG) or relevant degree (for PG). More details at https://mlritm.ac.in/admissions/",
"courses?",
"MLRITM offers B.Tech in CSE, ECE, EEE, Mechanical, Civil, AI & ML, Data Science, and Cyber Security. It also offers M.Tech and MBA programs. Explore all programs at https://mlritm.ac.in/courses/",
"faculty?",
"The college has highly qualified faculty with PhDs and M.Tech degrees across all departments, focusing on research, innovation, and academic excellence. Meet faculty at https://mlritm.ac.in/faculty/",
"research?",
"MLRITM promotes research through its R&D Cell and Innovation Council, encouraging projects, publications, and conferences such as AISTM 2025. Learn more at https://mlritm.ac.in/research/",
"examinations?",
"Examinations at MLRITM follow the academic calendar with internal assessments and semester-end exams. Notifications, regulations, and circulars are posted on https://mlritm.ac.in/examinations/",
"timetables?",
"Academic calendars and class timetables for all departments are updated every semester on the MLRITM website. Students can view them at https://mlritm.ac.in/academic-calender/",
"placements?",
"MLRITM has an active placement cell connecting students with top recruiters like TCS, Accenture, Infosys, and Tech Mahindra. Placement reports and statistics are available at https://mlritm.ac.in/placement-statistics/",
"campus events?",
"MLRITM conducts regular technical fests, cultural programs, seminars, workshops, and innovation events to enhance student engagement. Check upcoming events at https://mlritm.ac.in/events/"

"Goodbye",
"It was nice talking to you! Have a great day ahead 🌟"



]

trainer.train(conversation)