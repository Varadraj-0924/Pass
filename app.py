from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def check_pass_strength(password):
    if len(password) < 8:
        return "Weak pass(Too short)"

    if not re.search("[A-Z]", password):
        return "Weak pass (No uppercase letter)"

    if not re.search("[a-z]", password):
        return "Weak pass (No lowercase letter)"

    if not re.search("[0-9]", password):
        return "Weak pass (No digit)"

    if not re.search("[@#$%^&*!]", password):
        return "normal pass  (Add special character)"

    return "Strong passward"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check_password():
    data = request.get_json()
    password = data.get('password', '')
    
    if not password:
        return jsonify({'result': 'Please enter a password', 'status': 'error'})
    
    result = check_pass_strength(password)
    
    # Determine status for styling
    if 'Weak' in result:
        status = 'weak'
    elif 'normal' in result.lower():
        status = 'normal'
    else:
        status = 'strong'
    
    return jsonify({'result': result, 'status': status})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
