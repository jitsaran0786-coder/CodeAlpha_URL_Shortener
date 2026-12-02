
# Simple URL Shortener

## About the Project
This project is a Simple URL Shortener developed using Python, Flask, HTML, CSS, and JavaScript.

It converts long URLs into short links and redirects users to the original URL.

The project provides a simple and user-friendly web interface where users can enter long URLs and generate short links easily.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- REST API

## Features
- Generate unique short URLs
- Store URLs in SQLite database
- Redirect short URLs to original websites
- Validate user input
- Handle invalid URLs
- User-friendly frontend interface
- Copy generated short links
- Display success and error messages

## Project Structure

CodeAlpha_URL_Shortener/
│
├── app.py
├── check_db.py
├── urls.db
├── templates/
│   └── index.html
├── README.md
└── .gitignore

## How to Run

1. Install Python.
2. Create and activate a virtual environment.
3. Install Flask:

   pip install Flask

4. Run the application:

   python app.py

5. Open your browser:

   http://127.0.0.1:5000

## API Endpoint

POST /api/shorten

Example JSON request:

{
  "url": "https://www.google.com"
}

## Frontend
The frontend is developed using HTML, CSS, and JavaScript.

It allows users to:
- Enter a long URL.
- Generate a short URL.
- Copy the generated link.
- Open the original website through the short link.

## Developer
CodeAlpha Backend Development Internship

