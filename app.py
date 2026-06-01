from flask import Flask, render_template, request, redirect, session, flash
from flask_bcrypt import Bcrypt
import json
import os
import re
import pyotp

app = Flask(__name__)
app.secret_key = 'secret_key_123'
bcrypt = Bcrypt(app)

USER_FILE = 'users.json'

# Create users.json automatically
if not os.path.exists(USER_FILE):
    with open(USER_FILE, 'w') as f:
        json.dump([], f)


def load_users():
    with open(USER_FILE, 'r') as f:
        return json.load(f)


def save_users(users):
    with open(USER_FILE, 'w') as f:
        json.dump(users, f, indent=4)


def validate_password(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    return True


@app.route('/')
def home():
    return redirect('/login')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        email = request.form['email'].strip()
        password = request.form['password']

        if not username or not email or not password:
            flash('All fields are required!')
            return redirect('/register')

        if not re.match(r'[^@]+@[^@]+\.[^@]+', email):
            flash('Invalid email!')
            return redirect('/register')
    app.run(debug=True)