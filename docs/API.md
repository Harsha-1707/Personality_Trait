# API Documentation

Complete API reference for TypeSense AI endpoints.

## Base URL

```
http://127.0.0.1:5000
```

For production, replace with your deployed URL.

---

## Authentication

Currently, the API does not require authentication for basic text prediction endpoints. Twitter-based endpoints require API credentials configured in the `.env` file.

---

## Endpoints

### 1. Get Homepage

```http
GET /
```

**Description:** Returns the main landing page with personality prediction interface.

**Response Type:** HTML

**Example:**

```bash
curl http://127.0.0.1:5000/
```

---

### 2. Predict Personality from Text

```http
POST /predict
```

**Description:** Analyzes text and predicts MBTI personality type.

#### Request

**Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Body:**

```json
{
  "data": "string (required, min 50 characters recommended)"
}
```

**Example Request:**

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "data": "I love spending time alone with my thoughts and working on complex problems. I prefer making decisions based on logic rather than emotions."
  }'
```

#### Response

**Success (200 OK):**

```json
{
  "type": "INTJ"
}
```

**Error (400 Bad Request):**

```json
{
  "error": "No text data provided"
}
```

**Error (500 Internal Server Error):**

```json
{
  "error": "Prediction failed"
}
```

#### Personality Types

The `type` field will be one of 16 MBTI types:

- **Analysts:** INTJ, INTP, ENTJ, ENTP
- **Diplomats:** INFJ, INFP, ENFJ, ENFP
- **Sentinels:** ISTJ, ISFJ, ESTJ, ESFJ
- **Explorers:** ISTP, ISFP, ESTP, ESFP

---

### 3. Get Tweet Prediction Dashboard

```http
GET /tweet_pred
```

**Description:** Returns the dashboard page for detailed personality analysis.

**Response Type:** HTML

**Example:**

```bash
curl http://127.0.0.1:5000/tweet_pred
```

---

### 4. Predict from Twitter Handle

```http
POST /tweet_pred
```

**Description:** Fetches tweets from a Twitter handle and predicts personality.

> ⚠️ **Note:** Requires Twitter API credentials in `.env` file

#### Request

**Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Body:**

```json
{
  "handle": "string (required, Twitter username without @)"
}
```

**Example Request:**

```bash
curl -X POST http://127.0.0.1:5000/tweet_pred \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "handle": "elonmusk"
  }'
```

#### Response

**Success (200 OK):**

```json
{
  "type": "ENTJ",
  "traits": "Strategic, Analytical, Goal-oriented, Decisive",
  "career": "CEO, Engineer, Entrepreneur, Strategist",
  "people": "Steve Jobs, Margaret Thatcher, Gordon Ramsay, Harrison Ford",
  "name": "The Commander",
  "per_name": "ENTJ - The Commander"
}
```

**Error (500 Internal Server Error):**

```json
{
  "error": "Twitter API error message"
}
```

---

### 5. Predict from Followers

```http
POST /follow_pred
```

**Description:** Analyzes personality types of people you follow on Twitter.

> ⚠️ **Note:** Requires Twitter API credentials

#### Request

**Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Body:**

```json
{
  "handle": "string (required, Twitter username)"
}
```

**Example Request:**

```bash
curl -X POST http://127.0.0.1:5000/follow_pred \
  -H "Content-Type: application/json" \
  -d '{
    "handle": "username"
  }'
```

#### Response

**Success (200 OK):**

```json
{
  "type": "Mixed analysis based on followers"
}
```

---

### 6. Get Research Results

```http
GET /results
```

**Description:** Displays model performance metrics and research information.

**Response Type:** HTML

**Example:**

```bash
curl http://127.0.0.1:5000/results
```

---

## Data Models

### Personality Prediction Response

```typescript
interface PredictionResponse {
  type: string; // MBTI type (e.g., "INTJ")
  traits?: string; // Comma-separated traits
  career?: string; // Comma-separated careers
  people?: string; // Comma-separated famous people
  name?: string; // Type nickname (e.g., "The Architect")
  per_name?: string; // Full type name
}
```

### MBTI Type Structure

Each MBTI type consists of 4 letters:

1. **Energy Direction:**
   - `I`: Introversion
   - `E`: Extroversion

2. **Information Processing:**
   - `S`: Sensing
   - `N`: Intuition

3. **Decision Making:**
   - `T`: Thinking
   - `F`: Feeling

4. **Lifestyle:**
   - `J`: Judging
   - `P`: Perceiving

---

## Rate Limiting

Currently, no rate limiting is implemented. For production use, consider:

- Implementing rate limiting per IP
- Using API keys for authentication
- Setting up request quotas

---

## Error Handling

### Standard Error Response

```json
{
  "error": "Error message describing what went wrong"
}
```

### HTTP Status Codes

| Code | Meaning               | Description                |
| ---- | --------------------- | -------------------------- |
| 200  | OK                    | Request successful         |
| 400  | Bad Request           | Invalid request parameters |
| 404  | Not Found             | Endpoint doesn't exist     |
| 500  | Internal Server Error | Server-side error          |

---

## CORS

The API currently has CORS enabled for all origins. Configure this in `app.py`:

```python
from flask_cors import CORS

CORS(app)  # Allows all origins
```

For production, restrict to specific origins:

```python
CORS(app, origins=["https://yourdomain.com"])
```

---

## Examples

### Python Example

```python
import requests

# Text prediction
url = "http://127.0.0.1:5000/predict"
data = {
    "data": "I enjoy analyzing complex systems and finding logical solutions."
}
response = requests.post(url, json=data)
print(response.json())
# Output: {'type': 'INTP'}
```

### JavaScript Example

```javascript
// Text prediction
async function predictPersonality(text) {
  const response = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify({ data: text }),
  });

  const result = await response.json();
  console.log(result.type);
  // Output: INTJ
}
```

### cURL Example

```bash
# Simple text prediction
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"data": "Your text here..."}'
```

---

## Best Practices

### 1. Text Length

- Provide at least 50-100 characters for better accuracy
- Longer text (200+ characters) yields more reliable results

### 2. Text Quality

- Use natural, personal writing
- Informal text works better than formal text
- First-person narratives are ideal

### 3. Error Handling

Always handle potential errors:

```javascript
try {
  const response = await fetch(url, options);
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  const data = await response.json();
  return data;
} catch (error) {
  console.error("Prediction failed:", error);
}
```

### 4. Timeout

Set appropriate timeouts for requests (predictions can take 1-3 seconds):

```python
response = requests.post(
    url,
    json=data,
    timeout=10  # 10 second timeout
)
```

---

## Changelog

### Version 2.0 (January 2026)

- Redesigned homepage with modern UI
- Added text-based prediction interface
- Improved response times
- Updated documentation

### Version 1.0

- Initial release
- Twitter-based predictions
- BERT model integration
- Basic dashboard

---

## Support

For API issues or questions:

- Review the [DOCUMENTATION.md](./DOCUMENTATION.md)
- Check the [RUN.md](./RUN.md) guide
- Ensure the server is running correctly

---

**Last Updated:** January 2026  
**API Version:** 2.0
