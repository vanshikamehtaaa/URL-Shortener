# URL Shortener

A simple Flask + SQLite URL shortener with a REST API and click tracking.

## Setup & Run

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5001`

## REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/urls` | Create a short URL (`{"long_url": "https://example.com"}`) |
| `GET` | `/api/urls` | Get all shortened URLs |
| `GET` | `/<short_code>` | Redirect to the original URL and increment clicks |

## Example

```bash
# Shorten a URL
curl -X POST http://localhost:5001/api/urls \
  -H "Content-Type: application/json" \
  -d '{"long_url": "https://example.com"}'

# List all URLs
curl http://localhost:5001/api/urls
```
