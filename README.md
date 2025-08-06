# Trade Insights API

This project is a FastAPI-based backend service that analyzes real-time market trends and provides trade opportunity insights for various sectors in India using Google's Gemini AI API.

---

## Features

- FastAPI backend
- Bearer token authentication
- AI-generated market analysis via Gemini (`gemini-1.5-flash-latest`)
- Rate limiting (5 requests/min per IP)
- Generates Markdown report for each sector
- Clean architecture (data → AI → response)

---

## API Endpoint

### `GET /analyze/{sector}`

**Headers:**

```http
Authorization: Bearer secret-token
```
