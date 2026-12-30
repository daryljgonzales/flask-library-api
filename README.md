# Library API

A small REST API in Python and Flask for a library's books. It lists, adds, updates and deletes them with JSON.

**Built by** Daryl Gonzales for SEP300 at Seneca Polytechnic, November 2026.

## What it does

| Request | What it does |
|---|---|
| `GET /books` | Lists every book |
| `GET /books/available` | Lists the books that can be borrowed |
| `GET /books/101` | Shows one book |
| `POST /books` | Adds a book, and refuses an id that is already taken |
| `PUT /books/101` | Updates a book |
| `DELETE /books/101` | Deletes a book |

A book that doesn't exist gets a 404 and a short message.

## Run it

```
pip install -r requirements.txt
flask run
curl http://127.0.0.1:5000/books
```

## What I'd improve next

- Keep the books in SQLite, so they are still there after a restart
- Check every field before saving a book
- Add tests
