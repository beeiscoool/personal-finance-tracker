# Personal Finance Tracker

## Description

Personal Finance Tracker is a web application developed using Flask, Python, SQLite, HTML, and CSS. The purpose of this application is to help users manage and track their personal finances in a simple and organized way.

Users are able to register for an account, log in securely, add income and expense transactions, monitor their current balance, and view their transaction history. The application automatically calculates the user's financial balance based on all recorded transactions.

This project was created as my CS50 Final Project to demonstrate my understanding of web development, backend programming, databases, session management, and frontend design.

---

## Features

- User registration and login system
- Session management using Flask-Session
- Add income transactions
- Add expense transactions
- Automatic balance calculation
- Transaction history tracking
- SQLite database integration
- Simple and modern user interface

---

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Flask-Session
- CS50 SQL Library

---

## Project Structure

```text
project/
│
├── app.py
├── finance.db
├── requirements.txt
├── README.md
│
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── add.html
│   └── history.html
│
├── static/
│   └── styles.css
```

---

## File Explanations

### app.py
Contains the main Flask application routes and backend logic.

### finance.db
SQLite database used to store user accounts and transaction data.

### templates/
Contains all HTML pages used in the application.

### static/styles.css
Contains all CSS styling used to improve the appearance of the application.

---

## Design Choices

I decided to create a finance tracking web application because personal finance management is useful and relevant in daily life. The application was designed to be simple, user-friendly, and easy to navigate.

Flask was chosen because it provides a lightweight and flexible framework for building web applications with Python. SQLite was selected because it is lightweight and easy to integrate into small projects.

The homepage acts as a dashboard displaying the user's current balance and recent transactions. Separate pages were created for adding transactions and viewing history to keep the application organized and clean.

CSS styling was added to create a more modern and visually appealing interface.

---

## Challenges Faced

One challenge faced during development was managing user sessions correctly and preventing users from accessing certain pages without logging in.

Another challenge was connecting the SQLite database and dynamically displaying transaction data on different pages.

These issues were solved using Flask session management and SQL queries.

---

## Future Improvements

- Add financial charts and graphs
- Add transaction categories
- Add monthly spending reports
- Add profile customization
- Improve mobile responsiveness

---

## How to Run the Project

### 1. Install required packages

```bash
pip install -r requirements.txt
```

### 2. Run the Flask application

```bash
flask --app app run
```

### 3. Open the generated local server link in the browser

---

## Author

Ranjita Ranee
