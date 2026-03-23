# Smart Productivity Tracker (CLI)

## 📌 Overview
The Smart Productivity Tracker is a command-line application that helps students track how they spend their time daily. It analyzes study and distraction time, generates a productivity score, and provides insights along with a visual graph.

---

## ❗ Problem
Students often feel busy but are not aware of how much time is actually spent on productive work. A significant amount of time is lost in distractions without proper tracking.

---

## 🎯 Solution
This project allows users to log daily activities and:
- Calculate time spent on each activity  
- Separate study and distraction time  
- Generate a productivity score  
- Provide useful insights  
- Display results using a graph  

---

## ⚙️ Features
- Log activities with start and end time  
- Categorize activities (study / distraction)  
- Automatic time calculation (handles midnight case)  
- Productivity score calculation  
- Insight generation  
- Graph visualization using matplotlib  

---

## 🛠️ Tech Stack
- Python  
- JSON (data storage)  
- Matplotlib  

---

## ▶️ How to Run

1. Install Python  
2. Install required library:
    python3 -m pip install matplotlib       #for mac
    pip install matplotlib                  #for windows
3. Run the program:
    python3 main.py
4. Choose options:
- Log Activity  
- Show Summary  

---

## 📊 Example Output
- Study Time: 180 minutes  
- Distraction Time: 192 minutes  
- Productivity Score: 48.39%  

A graph is displayed comparing study and distraction time.

---

## 🧠 What I Learned
- File handling using JSON  
- Time calculation and edge case handling  
- Structuring Python programs  
- Basic data analysis  
- Data visualization using matplotlib 