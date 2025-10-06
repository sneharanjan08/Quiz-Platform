# 🧠 Online Quiz Platform

An interactive **Quiz Application** built with **HTML, CSS, JavaScript**, and **Python**.  
This platform allows users to take quizzes on multiple topics, track their scores, and view leaderboards — all within a clean, responsive interface.

---

## 🚀 Features

- **User Login System** – Personalized quiz sessions and score history.  
- **Dynamic Quiz Rendering** – Questions and options are generated dynamically from JSON data.  
- **Multiple Quiz Categories** – Includes Python, Science, Math, General Knowledge, and more.  
- **Score Tracking & Leaderboard** – View your performance and compare with top scorers.  
- **Persistent Storage** – Uses LocalStorage (web) and JSON files (Python) for saving scores.  
- **Responsive Design** – Works smoothly on desktop and mobile devices.  
- **Modular & Extensible** – Easily add new topics and questions.

---

## 🧩 Tech Stack

**Frontend:** HTML, CSS, JavaScript  
**Backend:** Python  
**Data Storage:** JSON, LocalStorage  

---

## 🖥️ How to Run

### 🔹 Option 1: Web Version
1. Open the `index.html` file in your browser.
2. Enter your name, choose a quiz topic, and start playing!

### 🔹 Option 2: Python CLI Version
1. Make sure Python is installed on your system.
2. Run the following command in your terminal
```bash
   python main.py
Follow the on-screen instructions to take a quiz, view your scores, or check the leaderboard.

📁 Project Structure
graphql
Copy code
├── index.html       # Web interface for the quiz
├── main.py          # Python CLI quiz program
├── quizzes.json     # Stores quiz questions and answers
├── scores.json      # Stores user scores
├── styles.css       # Styling for the web interface
🏆 Future Enhancements
Add timer-based quizzes and difficulty levels
Include user authentication with Flask or Django
Store data in a database instead of JSON files
Add progress tracking and analytics dashboard
