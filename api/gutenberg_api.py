import requests

BASE_URL = "https://gutendex.com/books"


def search_book(title):
    """
    Search a book on Gutendex API.
    """

    try:
        response = requests.get(
            BASE_URL,
            params={"search": title},
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        return None


def get_read_link(title):
    """
    Return the Gutenberg reading link.
    """

    result = search_book(title)

    if result and result["results"]:

        book = result["results"][0]

        return book["formats"].get("text/html")

    return None


def get_book_text(title):
    """
    Return the plain text of a Gutenberg book.
    """

    result = search_book(title)

    if result and result["results"]:

        book = result["results"][0]

        text_url = book["formats"].get("text/plain; charset=utf-8")

        if text_url:

            try:
                response = requests.get(
                    text_url,
                    timeout=20
                )

                response.raise_for_status()

                return response.text

            except requests.exceptions.RequestException:
                return None

    return None


def search_books(query):
    """
    Search multiple books from Gutendex.
    """

    try:

        response = requests.get(
            BASE_URL,
            params={"search": query},
            timeout=15
        )

        response.raise_for_status()

        return response.json().get("results", [])

    except requests.exceptions.RequestException:
        return []


# MAIN FUNCTION
if __name__ == "__main__":

    text = get_book_text("Pride and Prejudice")

    if text:
        print(text[:1000])
    else:
        print("Book not found.")