
# Simple URL Shortener

## About the Project
This project is a Simple URL Shortener developed using Python and Flask.

It converts long URLs into short links and redirects users to the original URL.

## Technologies Used
- Python
- Flask
- SQLite
- REST API

## Features
- Generate unique short URLs
- Store URLs in SQLite database
- Redirect short URLs to original websites
- Validate user input
- Handle invalid URLs

## How to Run

1. Install Python.
2. Install Flask:

   pip install Flask

3. Run the application:

   python app.py

4. Open your browser:

   http://127.0.0.1:5000

## API Endpoint

POST /api/shorten

Example JSON request:

{
  "url": "https://www.google.com"
}

## Developer
CodeAlpha Backend Development Internship
