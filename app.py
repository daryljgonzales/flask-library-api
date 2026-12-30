"""A small REST API for a library's books."""

from flask import Flask, jsonify, request

books = [
    {"id": 101, "title": "1984", "author": "George Orwell", "available": True},
    {
        "id": 102,
        "title": "The Hobbit",
        "author": "J. R. R. Tolkien",
        "available": False,
    },
    {"id": 103, "title": "Frankenstein", "author": "Mary Shelley", "available": True},
]

app = Flask(__name__)


# Read
@app.get("/books")
def get_books():
    return jsonify(books)


@app.get("/books/<int:id>")
def get_book(id):
    for book in books:
        if book["id"] == id:
            return jsonify(book)

    return jsonify({"error": "Book not found"}), 404


# Add
@app.post("/books")
def add_book():
    new_book = request.get_json()

    if "id" not in new_book:
        return jsonify({"error": "A book needs an id"}), 400

    for book in books:
        if book["id"] == new_book["id"]:
            return jsonify({"error": "Duplicate Book"}), 400

    books.append(new_book)
    return jsonify(new_book), 201


# Update
@app.put("/books/<int:id>")
def update_book(id):
    updated_book = request.get_json()
    updated_book.pop("id", None)

    for book in books:
        if book["id"] == id:
            book.update(updated_book)
            return jsonify(book)

    return jsonify({"error": "Book not found"}), 404


# Delete
@app.delete("/books/<int:id>")
def delete_book(id):
    for book in books:
        if book["id"] == id:
            books.remove(book)
            return jsonify({"message": "Book deleted"})

    return jsonify({"error": "Book not found"}), 404


# Only the books that can be borrowed
@app.get("/books/available")
def get_available_books():
    available_books = []
    for book in books:
        if book["available"]:
            available_books.append(book)

    return jsonify(available_books)
