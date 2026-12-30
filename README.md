# NoteNest

A tiny notes API built with FastAPI. Create, search and tag notes over HTTP.
NoteNest is a practice repository for learning open-source contribution workflows.

## Features

- CRUD for notes
- Text search
- A small browser UI at `/ui`
- Interactive OpenAPI docs at `/docs`

## Getting started

See [INSTALL.md](INSTALL.md).

## API overview

| Method | Path          | Description                    |
|--------|---------------|--------------------------------|
| POST   | `/notes`      | Create a note                  |
| GET    | `/notes`      | List notes (`skip`, `limit`, `q`) |
| GET    | `/notes/{id}` | Get one note                   |
| PATCH  | `/notes/{id}` | Update a note                  |
| DELETE | `/notes/{id}` | Delete a note                  |
| GET    | `/health`     | Health check (status and env)  |

## Contributing

### `curl` examples

### `curl` examples

```bash

curl -s -X POST [http://127.0.0.1:8000/notes](http://127.0.0.1:8000/notes) \
  -H "Content-Type: application/json" \
  -d '{"title":"My first note","body":"","tags":[]}'


curl -s [http://127.0.0.1:8000/notes](http://127.0.0.1:8000/notes)


curl -s [http://127.0.0.1:8000/notes/1](http://127.0.0.1:8000/notes/1)


curl -s -X PATCH [http://127.0.0.1:8000/notes/1](http://127.0.0.1:8000/notes/1) \
  -H "Content-Type: application/json" \
  -d '{"title":"Updated title"}'


curl -s -X DELETE [http://127.0.0.1:8000/notes/1](http://127.0.0.1:8000/notes/1)


curl -s [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
```



We welcome contributions! Please read [CONTRIBUTING](CONTRIBUTION.md) before
opening a pull request. You will recieve a first response within a few days.

Every enpoint is documented automatically at `/docs` once the server is running.

## License

MIT
