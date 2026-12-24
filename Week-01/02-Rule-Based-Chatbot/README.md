
# Rule-Based Chatbot 🤖

### WEINTERN – AI Engineering Internship | Week 01 | Task 02

A conversational chatbot developed using Python, Regular Expressions (Regex), keyword mapping and predefined rules.

---

## 📌 Project Overview

The Rule-Based Chatbot is a simple conversational application that identifies user intentions through keyword matching and provides appropriate predefined responses.

It uses text preprocessing and regular expressions to recognize keywords in user messages. The chatbot supports multiple conversation topics and provides fallback responses when it encounters an unknown message.

## 🎯 Project Objectives

- Understand the fundamentals of rule-based chatbots.
- Implement intent recognition using keyword mapping.
- Apply regular expressions for pattern matching.
- Develop predefined responses for different user intents.
- Implement fallback responses for unrecognized messages.
- Build an interactive conversational chatbot using Python.

## ✨ Features

- **Intent Recognition:** Identifies user intentions using predefined keywords.
- **Text Preprocessing:** Converts text to lowercase and removes punctuation and unnecessary spaces.
- **Regex Pattern Matching:** Uses regular expressions to identify keywords and phrases.
- **Multiple Conversation Topics:** Supports greetings, Python, AI/ML, projects and internships, thanks, and goodbye.
- **Random Responses:** Selects responses randomly to reduce repetition.
- **Fallback Handling:** Responds appropriately when an input is not recognized.
- **Continuous Conversation:** Allows users to chat until they choose to exit.
- **Automated Testing:** Includes a separate Python testing script.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| re module | Regular expressions and text processing |
| random module | Random response selection |
| VS Code | Development environment |

**Dependencies:** No external Python packages are required. The project uses Python standard library modules.

## 💬 Supported Conversation Topics

| Intent | Example User Messages |
|---|---|
| Greeting | Hello, Hi, Good morning |
| Python | What is Python? |
| AI/ML | Explain AI, What is Machine Learning? |
| Projects | Tell me about projects |
| Internship | Tell me about internships |
| Thanks | Thank you, Thanks |
| Goodbye | Bye, Goodbye |

## 📂 Project Structure

```text
02-Rule-Based-Chatbot/
│
├── chatbot.py
│
├── test_chatbot.py
│
├── README.md
│
├── requirements.txt
│
├── .gitignore
│
├── screenshots/
│   └── chatbot_demo.png
│
└── documentation/
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/75Tejas/WeIntern-AI-Internship.git
```

### 2. Navigate to the chatbot directory

```bash
cd WeIntern-AI-Internship/Week-01/02-Rule-Based-Chatbot
```

### 3. Run the chatbot

```bash
python chatbot.py
```

### 4. Run automated tests

```bash
python test_chatbot.py
```

## 🧠 How the Chatbot Works

The chatbot follows a sequence of steps to process user messages and generate responses.

1. **User Input:** Accepts a message from the user.
2. **Text Preprocessing:** Converts the message into lowercase and removes punctuation and extra spaces.
3. **Intent Recognition:** Searches for predefined keywords using regular expressions.
4. **Keyword Mapping:** Identifies the corresponding intent using a Python dictionary.
5. **Response Generation:** Selects a predefined response associated with the detected intent.
6. **Fallback Handling:** Returns a fallback response if no matching intent is found.
7. **Conversation Management:** Continues the conversation until the user enters a goodbye message.

### Chatbot Workflow

```text
       User Input
            |
            v
     Text Preprocessing
            |
            v
     Intent Recognition
            |
            v
       Keyword Matching
            |
            v
    Response Generation
            |
       +----+----+
       |         |
    Matched   Not Matched
       |         |
       v         v
   Appropriate  Fallback
    Response    Response
       |         |
       +----+----+
            |
            v
       User Output
```

## 🧪 Testing and Results

The project includes an automated testing script named `test_chatbot.py`.

The testing script checks different user inputs and compares the actual detected intents with the expected intents.

Test cases include:

- Greeting recognition.
- Python-related questions.
- Artificial Intelligence and Machine Learning questions.
- Project and internship-related questions.
- Thank-you messages.
- Goodbye messages.
- Unknown user inputs.
- Empty messages.

**Reported Testing Result: 15 out of 15 test cases passed (100% pass rate).**

## 📸 Project Demonstration

Screenshots of the working chatbot and testing output are available in the `screenshots/` directory.

## ⚠️ Limitations

- The chatbot uses predefined rules rather than machine learning.
- It recognizes only keywords and phrases included in its dictionary.
- It cannot understand complex sentences or maintain conversational context.
- It may not correctly interpret messages containing multiple intents.
- New topics and responses must be manually added.

## 🚀 Future Enhancements

- Improve keyword matching and handle ambiguous messages.
- Add more conversation topics.
- Implement conversation history.
- Develop a graphical user interface (GUI).
- Explore NLP-based intent classification.
- Improve handling of different user sentence structures.

## 📚 Learning Outcomes

Through this project, I learned:

- Fundamentals of rule-based chatbot development.
- Python dictionaries and functions.
- Text preprocessing techniques.
- Regular expressions and pattern matching.
- Intent recognition using keyword mapping.
- Response generation and fallback handling.
- Automated software testing.

## 👨‍💻 Author

**Tejas Vinayak Mahajan**

AI/ML Specialization  
AI Engineering Intern – WEINTERN

## 🏢 Internship Information

**Organization:** WEINTERN  
**Program:** AI Engineering Internship  
**Week:** 01 – Foundations of Artificial Intelligence  
**Task:** 02 – Rule-Based Chatbot

---

*Developed as part of the WEINTERN AI Engineering Internship – Week 01 Assignment.*
