from flask import Flask, render_template, request
import pandas as pd
import mysql.connector
from sklearn.linear_model import LinearRegression
import warnings

# Filter out unnecessary warnings to keep the console clean
warnings.filterwarnings("ignore")

app = Flask(__name__)

# Function to handle the Machine Learning prediction logic
def get_ai_prediction(att, marks):
    try:
        # Establishing connection to the local MySQL database
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="student_db"
        )
        
        # Loading data from the 'performance' table into a Pandas DataFrame
        df = pd.read_sql("SELECT attendance, assignment_marks, final_score FROM performance", db)
        
        # Defining features (X) and target variable (y)
        X = df[['attendance', 'assignment_marks']]
        y = df['final_score']
        
        # Initializing and training the Linear Regression model
        model = LinearRegression().fit(X, y)
        
        # Making a prediction based on user input
        prediction = model.predict([[att, marks]])
        
        # Closing the database connection
        db.close()
        
        # --- Capping the result between 0 and 100 ---
        final_result = round(prediction[0], 2)
        
        if final_result > 100:
            final_result = 100.0
        elif final_result < 0:
            final_result = 0.0
            
        return final_result
        
    except Exception as e:
        return f"Error: {str(e)}"

# Route to render the Home page
@app.route('/')
def home():
    return render_template('index.html')

# Route to handle form submission and display prediction results
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Retrieve data submitted via the HTML form
        try:
            attendance = int(request.form['attendance'])
            marks = int(request.form['marks'])
            
            # Fetch the result from the AI prediction function
            result = get_ai_prediction(attendance, marks)
            
            # Send the result back to the index.html page
            return render_template('index.html', prediction=result)
        except ValueError:
            return render_template('index.html', prediction="Invalid Input")

# Main entry point to run the Flask application
if __name__ == '__main__':
    app.run(debug=True)