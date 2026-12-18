
# Book Explorer

A web application built with Python and Flask that allows
users to search for books and explore book information
using the Open Library Search API.

## Features

- Search books by title or author.
- Display book titles and authors.
- Show first publication year.
- Display edition counts.
- Display book cover images when available.
- Handle empty search results.
- Handle API connection errors.
- Responsive website design.

## Technologies Used

- Python
- Flask
- Requests
- HTML5
- CSS3
- Jinja2
- Open Library API

## Project Structure

Book-Explorer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css

## Installation and Setup

### 1. Clone the repository
https://github.com/seemak1826/book-explorer.git
### 2. Navigate into the project folder

cd Book-Explorer

### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the virtual environment

Windows PowerShell:

.venv\Scripts\Activate.ps1

### 5. Install dependencies

python -m pip install -r requirements.txt

### 6. Run the application

python app.py

### 7. Open the website

http://127.0.0.1:5000/

## API Used

Open Library Search API:

https://openlibrary.org/developers/api

## Learning Outcomes

- Learned how to consume a REST API using Python.
- Practiced sending HTTP GET requests.
- Worked with JSON responses.
- Built a web application using Flask.
- Passed Python data to HTML using Jinja.
- Implemented search functionality.
- Practiced error handling.
- Designed a responsive frontend using CSS.

## Future Improvements

- Add book details pages.
- Add pagination.
- Add search filters.
- Allow users to save favourite books.
- Add automated tests.


## Screenshots

### Homepage

![Homepage](screenshots/homepage.png)
### Search Results

![Search Results](screenshots/search-result.png)


## Author

Seema Kushwaha
