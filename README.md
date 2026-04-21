🎓 Student Grade Predictor AI

A web-based Machine Learning application built to predict a student's final exam results. This project was developed for the **Faculty of Applied Science, University of Sri Jayewardenepura**.

---

## 🚀 Project Overview
This application uses a **Linear Regression** model to predict the final score of a student based on two key features:
1. **Attendance Percentage**
2. **Assignment Marks**

The UI is designed with a modern **Glassmorphism** look, inspired by ocean-themed minimalist aesthetics.

## ✨ Key Features
- **Accurate AI Predictions:** Powered by Python's Scikit-learn library.
- **Smart Result Capping:** Ensures the predicted score never exceeds 100 or drops below 0.
- **Database Integration:** Uses MySQL (via XAMPP) to store and retrieve performance data.
- **Modern UI:** Responsive design with a professional background.

## 🛠️ Tech Stack
| Component | Technology |
| :--- | :--- |
| **Backend** | Python (Flask) |
| **Machine Learning** | Scikit-learn, Pandas |
| **Database** | MySQL |
| **Frontend** | HTML5, CSS3 |

## ⚙️ How to Setup
1. **Clone the Repo:**
   ```bash
   git clone [https://github.com/Ishanii22/Student-Grade-Predictor-AI.git](https://github.com/Ishanii22/Student-Grade-Predictor-AI.git)
Install Libraries:

Bash
pip install flask pandas scikit-learn mysql-connector-python
Database Setup:

Start Apache & MySQL in XAMPP.

Create a database named student_db.

Import your SQL file to the performance table.

Run the App:

Bash
python app.py
