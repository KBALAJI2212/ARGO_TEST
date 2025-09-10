from flask import Flask, session, request, jsonify, render_template
import random

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # Needed for session management

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start_game():
    # Generate a new secret number and store in session
    session['secret_number'] = random.randint(1, 100)
    session['attempts'] = 0
    return jsonify({"message": "New game started! Guess a number between 1 and 100."})

@app.route('/guess', methods=['POST'])
def guess():
    if 'secret_number' not in session:
        return jsonify({"error": "Game not started. Please start a new game."}), 400

    data = request.get_json()
    guess = data.get('guess')
    
    try:
        guess = int(guess)
    except (ValueError, TypeError):
        return jsonify({"error": "Please provide a valid integer guess."}), 400
    
    secret_number = session['secret_number']
    session['attempts'] += 1
    
    if guess < secret_number:
        return jsonify({"result": "Too low!"})
    elif guess > secret_number:
        return jsonify({"result": "Too high!"})
    else:
        attempts = session['attempts']
        session.pop('secret_number', None)  # End game
        session.pop('attempts', None)
        return jsonify({"result": f"Congratulations! You guessed it in {attempts} attempts."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
