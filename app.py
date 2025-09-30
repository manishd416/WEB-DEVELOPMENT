# app.py

import random
from flask import Flask, render_template, request, session

# Initialize the Flask application
app = Flask(__name__)
# A secret key is needed to use the session feature
app.secret_key = 'your_very_secret_key'

# This is the main route for our web page
@app.route('/', methods=['GET', 'POST'])
def guess_game():
    # --- Game Initialization (when the page is first loaded) ---
    if 'answer' not in session:
        # Set the range for the number
        low = 1
        high = 100
        # Generate a new random number and store it in the user's session
        session['answer'] = random.randint(low, high)
        # Initialize the guess count
        session['guesses'] = 0

    message = "" # This will hold our feedback message ("Too high", "Too low", etc.)

    # --- Guess Processing (when the user submits the form) ---
    if request.method == 'POST':
        # Get the user's guess from the form. We get it as a string.
        guess_str = request.form.get('guess')

        if guess_str and guess_str.isdigit():
            guess = int(guess_str)
            session['guesses'] += 1 # Increment the guess count

            # Your game logic, adapted for the web
            if guess < session['answer']:
                message = "Too low! Try again."
            elif guess > session['answer']:
                message = "Too high! Try again."
            else:
                message = f"You're CORRECT! The answer was {session['answer']}. You guessed it in {session['guesses']} tries."
                # Reset the game for the next round by clearing the old answer
                session.pop('answer', None)
        else:
            message = "That's not a valid number! Please enter a number between 1 and 100."

    # Render the HTML page and pass the message to it
    return render_template('index.html', message=message)

# This line allows you to run the app by executing "python app.py"
if __name__ == '__main__':
    app.run(debug=True)