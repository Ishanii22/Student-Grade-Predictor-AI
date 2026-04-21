import pandas as pd
import mysql.connector
from sklearn.linear_model import LinearRegression
import warnings

# Ignore unnecessary UserWarnings to keep the output clean
warnings.filterwarnings("ignore", category=UserWarning)

try:
    # 1. Database Connection
    # Establishing connection to the local MySQL server
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="", 
        database="student_db"
    )

    # 2. Data Retrieval
    # Fetching historical student performance data from the database
    query = "SELECT attendance, assignment_marks, final_score FROM performance"
    df = pd.read_sql(query, db)

    # 3. AI Model Training
    # Features: Attendance and Assignment Marks | Target: Final Score
    X = df[['attendance', 'assignment_marks']]
    y = df['final_score']
    
    # Initializing and training the Linear Regression model
    model = LinearRegression()
    model.fit(X, y)

    print("--- AI Student Grade Predictor (Database Connected) ---")
    
    # 4. User Input
    # Taking real-time inputs for prediction
    att = int(input("Enter Attendance Percentage (0-100): "))
    marks = int(input("Enter Assignment Marks (0-100): "))

    # 5. Prediction Logic
    # Creating a DataFrame for input to avoid feature name warnings
    input_data = pd.DataFrame([[att, marks]], columns=['attendance', 'assignment_marks'])
    prediction = model.predict(input_data)

    print(f"\nAI Predicted Final Score: {prediction[0]:.2f}")

# Error handling for database and general exceptions
except mysql.connector.Error as err:
    print(f"Database Connection Error: {err}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    # Ensuring the database connection is closed if it was opened
    if 'db' in locals() and db.is_connected():
        db.close()