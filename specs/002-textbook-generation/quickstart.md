# Quickstart Guide: Textbook Generation API

This guide provides a quick overview of how to interact with the Textbook Generation API.

## Base URL

`/api/v1`

## Authentication

Authentication details are currently not specified. Assume public access for initial development, but robust authentication (e.g., API keys, OAuth2) will be required for production.

## Generating a Chapter

To initiate the generation of a new textbook chapter, send a `POST` request to the `/generate/chapter` endpoint.

### Example Request (Python with `requests`)

```python
import requests

base_url = "http://localhost:8000/api/v1" # Replace with actual API base URL

payload = {
    "topic": "Humanoid Robot Locomotion",
    "num_chunks": 3
}

response = requests.post(f"{base_url}/generate/chapter", json=payload)

if response.status_code == 202:
    print("Chapter generation initiated successfully:")
    print(response.json())
else:
    print("Error initiating chapter generation:")
    print(response.status_code, response.text)
```

### Example Response

```json
{
  "message": "Chapter generation initiated",
  "chapter_id": "humanoid-locomotion-001",
  "status_link": "/api/v1/chapter/humanoid-locomotion-001/status"
}
```

## Querying the Chatbot

To get an answer from the RAG chatbot, send a `POST` request to the `/chatbot/query` endpoint.

### Example Request (Python with `requests`)

```python
import requests

base_url = "http://localhost:8000/api/v1" # Replace with actual API base URL

payload = {
    "query": "What are the common challenges in humanoid robot balance?",
    "session_id": "user-session-abc"
}

response = requests.post(f"{base_url}/chatbot/query", json=payload)

if response.status_code == 200:
    print("Chatbot response:")
    print(response.json())
else:
    print("Error querying chatbot:")
    print(response.status_code, response.text)
```

### Example Response

```json
{
  "response_text": "Common challenges in humanoid robot balance include maintaining stability during dynamic movements, adapting to uneven terrain, and compensating for external disturbances.",
  "citations": [
    {
      "chapter_id": "humanoid-locomotion",
      "section_id": "balance-challenges",
      "excerpt": "...maintaining stability during dynamic movements..."
    }
  ]
}
```

## Checking Chapter Generation Status

To check the progress of a chapter generation task, send a `GET` request to the `/chapter/{chapter_id}/status` endpoint.

```python
import requests

base_url = "http://localhost:8000/api/v1"
chapter_id = "humanoid-locomotion-001"

response = requests.get(f"{base_url}/chapter/{chapter_id}/status")

if response.status_code == 200:
    print("Chapter status:")
    print(response.json())
else:
    print("Error getting chapter status:")
    print(response.status_code, response.text)
```

## Retrieving a Content Chunk

To retrieve the raw Markdown content of a generated chunk, send a `GET` request to the `/chapter/{chapter_id}/chunk/{chunk_id}` endpoint.

```python
import requests

base_url = "http://localhost:8000/api/v1"
chapter_id = "humanoid-locomotion-001"
chunk_id = "balance-challenges-001"

response = requests.get(f"{base_url}/chapter/{chapter_id}/chunk/{chunk_id}")

if response.status_code == 200:
    print("Content chunk markdown:")
    print(response.text)
else:
    print("Error retrieving chunk:")
    print(response.status_code, response.text)
```
