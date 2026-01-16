# Password Strength Checker - Web Application

A web-based password strength checker that evaluates passwords based on multiple criteria.

## Features

- 🌐 Modern web interface
- ⚡ Real-time password strength checking
- 🎨 Beautiful, responsive UI
- 🔒 Secure password input with show/hide toggle
- ✅ Clear password requirements display

## Installation

1. Make sure you have Python installed (Python 3.7+)

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask web server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter a password in the input field and click "Check Password Strength" or wait for automatic checking.

## Password Strength Criteria

The checker evaluates passwords based on:
- ✅ Minimum length of 8 characters
- ✅ Contains at least one uppercase letter (A-Z)
- ✅ Contains at least one lowercase letter (a-z)
- ✅ Contains at least one digit (0-9)
- ✅ Contains at least one special character (@#$%^&*!)

## Results

- **Weak**: Password doesn't meet basic requirements
- **Normal**: Password meets basic requirements but lacks special characters
- **Strong**: Password meets all requirements

## Files

- `app.py` - Flask web application
- `task1.py` - Password strength checking logic
- `templates/index.html` - Web interface
- `requirements.txt` - Python dependencies

## Usage

Simply enter a password in the web interface and the application will instantly evaluate its strength and provide feedback.
