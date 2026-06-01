# Secure Login System

A secure login web application built using **Python + Flask** that provides user registration, login authentication, password hashing, session management, logout functionality, and optional Two-Factor Authentication (2FA). This project is designed to improve account security and protect user credentials from common cyber threats.

---

## Project Overview

The **Secure Login System** is a cybersecurity-focused web application that allows users to securely create accounts and log in using encrypted passwords. Instead of storing passwords in plain text, the system uses **bcrypt hashing** to securely protect credentials. It also includes input validation, session handling, and OTP-based 2FA for additional protection.

This project does **not require database installation**, as user data is stored in a local **JSON file (`users.json`)**.

---

## Features

- User Registration  
- Secure User Login  
- Password Hashing using **bcrypt**  
- Password Strength Validation  
- Input Validation  
- Session Management  
- Logout Feature  
- Optional **Two-Factor Authentication (2FA)** using OTP  
- No Database Installation Required  
- User Data Stored in JSON File  

---

## Technologies Used

- Python  
- Flask  
- Flask-Bcrypt  
- PyOTP  
- HTML  
- CSS  
- JSON File Storage  

---

## Project Structure

```txt
secure-login-system/
│── app.py
│── users.json
│── README.md
│
├── templates/
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
└── static/
    └── style.css

## Installation

### Step 1: Install Python
Make sure Python is installed on your system.

Check Python version:

```bash
py --version
```

### Step 2: Install Required Libraries

Run the following command in CMD:

```bash
py -m pip install flask flask-bcrypt pyotp
```

---

## How to Run the Project

### Step 1: Open CMD

Navigate to your project folder:

```bash
cd "C:\python program\secure-login-system"
```

### Step 2: Run the Application

```bash
py app.py
```

If successful, you will see:

```txt
* Running on http://127.0.0.1:5000
```

### Step 3: Open Browser

Open the following URL:

```txt
http://127.0.0.1:5000
```

---

## Working Process

### 1. User Registration

- User enters username, email, and password.  
- Password strength is validated.  
- Password is hashed using **bcrypt**.  
- User details are securely saved in `users.json`.

### 2. User Login

- User enters registered email and password.  
- Password hash is verified securely.  
- Temporary session is created.

### 3. Two-Factor Authentication (2FA)

- A One-Time Password (OTP) is generated.  
- OTP appears in the CMD terminal.  
- User enters OTP to verify identity.  
- Access is granted after successful verification.

### 4. Dashboard Access

- Logged-in users can access the dashboard.  
- Unauthorized users cannot access protected pages.

### 5. Logout

- Session data is cleared.  
- User is securely logged out.

---

## Security Features

### Password Hashing

Passwords are securely encrypted using **bcrypt hashing**, preventing storage of plain text passwords.

### Input Validation

The system validates:

- Email format  
- Empty fields  
- Password strength  

### Session Management

Flask session management keeps users securely logged in and prevents unauthorized access.

### Two-Factor Authentication (2FA)

OTP verification adds an additional layer of account security.

### Data Protection

User information is stored securely in a JSON file instead of plain text credentials.

---

## Password Requirements

Password must contain:

- Minimum **8 characters**  
- At least **1 uppercase letter**  
- At least **1 lowercase letter**  
- At least **1 number**

### Example Password

```txt
Lakshita123
```

---

## Expected Output

- Registration Page  
- Login Page  
- OTP Verification Page  
- Dashboard Page  
- Logout System  

---

## Advantages

- Secure password storage using bcrypt  
- Easy to use and beginner-friendly  
- No database setup required  
- Secure session management  
- Provides additional security with OTP verification  
- Useful cybersecurity project for internships and resume building  

---

## Author

**Lakshita Mangal**  
Cyber Security / Python Project
