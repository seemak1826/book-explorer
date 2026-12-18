from flask import Flask,render_template,request
import requests

app = Flask(__name__)

def get_books(search_query):
    url = "https://openlibrary.org/search.json"

    params = {
        "q": search_query,
        "fields": "title,author_name,first_publish_year,cover_i,edition_count,key",
        "limit": 5
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        return data.get("docs", [])
    except requests.exceptions.RequestException as error:
        print("API Error:", error)
        return None

    except ValueError as error:
        print("JSON Error:", error)
        return None


@app.route("/", methods=["GET"])
def home():

    search_query = request.args.get("search", "").strip()

    books = []
    error_message = ""

    if search_query:
        books = get_books(search_query)

        if books is None:
            error_message = "Unable to connect to the book service. Please try again."

        elif not books:
            error_message = "No books found. Please try another search."

    return render_template(
        "index.html",
        books=books,
        search_query=search_query,
        error_message=error_message
    )


if __name__ == "__main__":
    app.run(debug=True)
