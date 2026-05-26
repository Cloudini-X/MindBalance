from flask import Flask, render_template, request
from backend.logic import calculate_wellbeing

app = Flask(__name__)

@app.route('/')
def home():
    # Displays the main form page
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if request.method == 'POST':
        # Grab the score entered by the user in the form
        user_score = request.form.get('user_score', 5)
        
        # Run it through our backend logic function
        feedback = calculate_wellbeing(user_score)
        
        # Send the feedback message to our results page
        return render_template('result.html', result_text=feedback)

if __name__ == '__main__':
    app.run(debug=True)