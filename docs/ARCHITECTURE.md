# Architecture Overview

Technical architecture documentation for TypeSense AI.

## System Architecture

### Overview Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                         Client Layer                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐             │
│  │  Browser   │  │   Mobile   │  │  API Client│             │
│  │  (Chrome,  │  │  (Safari,  │  │  (Python,  │             │
│  │  Firefox)  │  │  Chrome)   │  │  Node.js)  │             │
│  └──────┬─────┘  └──────┬─────┘  └──────┬─────┘             │
└─────────┼────────────────┼────────────────┼──────────────────┘
          │                │                │
          └────────────────┴────────────────┘
                           │ HTTP/HTTPS
┌──────────────────────────┼──────────────────────────────────┐
│                    Application Layer                         │
│                          │                                   │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                  Flask Web Server                      │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐            │ │
│  │  │  Routes  │  │Templates │  │  Static  │            │ │
│  │  │ (app.py) │  │  (HTML)  │  │ (CSS/JS) │            │ │
│  │  └────┬─────┘  └────┬─────┘  └────┬─────┘            │ │
│  └───────┼─────────────┼─────────────┼───────────────────┘ │
│          │             │             │                      │
└──────────┼─────────────┼─────────────┼──────────────────────┘
           │             │             │
┌──────────┼─────────────┼─────────────┼──────────────────────┐
│    Business Logic Layer│             │                       │
│          │             │             │                       │
│  ┌───────▼──────────┐  │             │                       │
│  │  predict_types.py│  │             │                       │
│  │  ┌────────────┐  │  │             │                       │
│  │  │ Text       │  │  │             │                       │
│  │  │ Cleaning   │  │  │             │                       │
│  │  └─────┬──────┘  │  │             │                       │
│  │  ┌─────▼──────┐  │  │             │                       │
│  │  │ BERT       │  │  │             │                       │
│  │  │ Tokenizer  │  │  │             │                       │
│  │  └─────┬──────┘  │  │             │                       │
│  │  ┌─────▼──────┐  │  │             │                       │
│  │  │ Prediction │  │  │             │                       │
│  │  └────────────┘  │  │             │                       │
│  └──────────────────┘  │             │                       │
│          │             │             │                       │
│  ┌───────▼──────────┐  │             │                       │
│  │ twitterscraper.py│  │             │                       │
│  │  (Optional)      │  │             │                       │
│  └──────────────────┘  │             │                       │
└────────────────────────┼─────────────┼───────────────────────┘
                         │             │
┌────────────────────────┼─────────────┼───────────────────────┐
│          Model Layer   │             │                        │
│                        │             │                        │
│  ┌────────────────────▼────────────────┐                     │
│  │     TensorFlow / Keras Backend      │                     │
│  │  ┌──────────────────────────────┐   │                     │
│  │  │   BERT Model (109.5M params) │   │                     │
│  │  │  ┌────────────────────────┐  │   │                     │
│  │  │  │  12 Transformer Layers │  │   │                     │
│  │  │  └────────────────────────┘  │   │                     │
│  │  │  ┌────────────────────────┐  │   │                     │
│  │  │  │  Custom Dense Layer    │  │   │                     │
│  │  │  │  (16 outputs - MBTI)   │  │   │                     │
│  │  │  └────────────────────────┘  │   │                     │
│  │  └──────────────────────────────┘   │                     │
│  └─────────────────────────────────────┘                     │
└──────────────────────────────────────────────────────────────┘
                         │
┌────────────────────────┼───────────────────────────────────┐
│          Data Layer    │                                    │
│  ┌─────────────────────▼──────────────┐                    │
│  │  File System Storage                │                    │
│  │  ┌──────────────┐ ┌──────────────┐ │                    │
│  │  │ Model Weights│ │  Tweet Data  │ │                    │
│  │  │   (.h5)      │ │    (.csv)    │ │                    │
│  │  └──────────────┘ └──────────────┘ │                    │
│  └─────────────────────────────────────┘                    │
└────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. Flask Web Server (`app.py`)

**Responsibilities:**

- Handle HTTP requests and responses
- Route management
- Template rendering
- CORS configuration
- Error handling

**Key Routes:**

```python
@app.route('/')                     # Homepage
@app.route('/predict', POST)        # Text prediction API
@app.route('/tweet_pred', GET/POST) # Twitter prediction
@app.route('/results')              # Research page
```

**Configuration:**

```python
app = Flask(__name__, static_folder="static")
CORS(app)  # Enable cross-origin requests
app.config['TEMPLATES_AUTO_RELOAD'] = True
```

---

### 2. Prediction Module (`predict_types.py`)

**Architecture:**

```python
┌─────────────────────────────────────┐
│     Module Initialization           │
│  - Load BERT tokenizer              │
│  - Load BERT model from .h5         │
│  - Load custom classifier weights   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Text Preprocessing              │
│  - Remove URLs, mentions            │
│  - Clean special characters         │
│  - Lowercase conversion             │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Tokenization                    │
│  - BERT WordPiece tokenization      │
│  - Padding/Truncation to 1500       │
│  - Add special tokens [CLS], [SEP]  │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Model Inference                 │
│  - Pass through BERT layers         │
│  - Extract [CLS] token embedding    │
│  - Dense layer prediction           │
│  - Softmax activation               │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│     Post-processing                 │
│  - Get argmax for prediction        │
│  - Map to MBTI type string          │
│  - Return result                    │
└─────────────────────────────────────┘
```

**Key Functions:**

```python
def predict_type(text: str) -> str:
    """Main prediction function for single text"""

def predict_tweet(handle: str) -> dict:
    """Predict from Twitter user's tweets"""

def predict_follow(handle: str) -> dict:
    """Predict from follower analysis"""
```

---

### 3. BERT Model Architecture

**Layer Breakdown:**

```
Input: Text string
  ↓
┌─────────────────────────────────────┐
│  Input Layer (1500 tokens)          │
│  - input_word_ids: [None, 1500]     │
└──────────────┬──────────────────────┘
               ↓
┌─────────────────────────────────────┐
│  BERT Base Model                     │
│  - 12 Transformer Blocks             │
│  - 768 hidden dimensions             │
│  - 12 attention heads per block      │
│  - Output: [None, 1500, 768]         │
│           + [CLS] token: [None, 768] │
└──────────────┬──────────────────────┘
               ↓
┌─────────────────────────────────────┐
│  Extract [CLS] Token                │
│  - Shape: [None, 768]                │
└──────────────┬──────────────────────┘
               ↓
┌─────────────────────────────────────┐
│  Dense Classification Layer          │
│  - Units: 16 (one per MBTI type)    │
│  - Activation: Softmax               │
│  - Output: [None, 16]                │
└──────────────┬──────────────────────┘
               ↓
Output: MBTI type probabilities
```

**Model Parameters:**

| Component   | Parameters      | Trainable |
| ----------- | --------------- | --------- |
| BERT Base   | 109,482,240     | Yes       |
| Dense Layer | 12,304          | Yes       |
| **Total**   | **109,494,544** | **Yes**   |

---

### 4. Data Flow

#### Text Prediction Flow

```
User Input: "I love solving complex problems..."
        ↓
┌──────────────────────────┐
│  1. HTTP POST Request    │
│     /predict             │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  2. Flask Route Handler  │
│     Extract JSON data    │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  3. Text Preprocessing   │
│     Clean & normalize    │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  4. BERT Tokenization    │
│     Convert to token IDs │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  5. Model Inference      │
│     Forward pass         │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  6. Prediction Mapping   │
│     Index → MBTI type    │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  7. JSON Response        │
│     {"type": "INTJ"}     │
└──────────────────────────┘
```

#### Twitter Prediction Flow

```
User Input: "username"
        ↓
┌──────────────────────────┐
│  1. POST /tweet_pred     │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  2. Twitter API Call     │
│     Fetch 50 tweets      │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  3. Save to CSV          │
│     twitter_data/        │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  4. Aggregate Text       │
│     Combine all tweets   │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  5. Predict via BERT     │
│     (Same as text flow)  │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  6. Enrich Results       │
│     Add traits, careers  │
└──────────┬───────────────┘
           ↓
┌──────────────────────────┐
│  7. Return Dashboard Data│
└──────────────────────────┘
```

---

### 5. Frontend Architecture

#### Homepage Structure

```
homepage.html
├── Header
│   ├── Logo
│   └── Navigation
│       ├── Home
│       ├── About
│       └── Research
│
├── Hero Section
│   ├── Title & Subtitle
│   └── Prediction Card
│       ├── Sample Text Buttons
│       ├── Text Input Area
│       ├── Character Counter
│       ├── Predict Button
│       ├── Loading Indicator
│       └── Results Display
│           ├── Personality Type
│           ├── Type Name
│           └── Dimension Cards
│
└── Info Section
    ├── BERT-Powered AI Card
    ├── 16 Personality Types Card
    └── Instant Analysis Card
```

#### State Management

```javascript
// Application state
const state = {
  inputText: "",
  isLoading: false,
  prediction: null,
  error: null,
};

// Event handlers
-useSample(index) - // Load sample text
  updateCharCount() - // Update counter
  predictPersonality() - // Make prediction
  displayResults(type); // Show results
```

---

### 6. Security Considerations

#### Current Implementation

**Strengths:**

- No database = no SQL injection risk
- No file uploads = no upload vulnerabilities
- Read-only prediction = no data modification

**Weaknesses:**

- No authentication
- No rate limiting
- No input validation beyond Flask basics
- Twitter credentials in environment variables

#### Recommended Improvements

1. **Input Validation:**

```python
def validate_input(text):
    if not text or len(text) < 10:
        raise ValueError("Text too short")
    if len(text) > 10000:
        raise ValueError("Text too long")
    return sanitize_text(text)
```

2. **Rate Limiting:**

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=get_remote_address)

@app.route('/predict', methods=['POST'])
@limiter.limit("10 per minute")
def predict():
    ...
```

3. **API Authentication:**

```python
from flask_httpauth import HTTPTokenAuth

auth = HTTPTokenAuth(scheme='Bearer')

@auth.verify_token
def verify_token(token):
    return check_token(token)

@app.route('/predict', methods=['POST'])
@auth.login_required
def predict():
    ...
```

---

### 7. Performance Optimization

#### Current Bottlenecks

1. **Model Loading:** ~15-20 seconds on startup
2. **Inference Time:** ~1-2 seconds per prediction
3. **Memory Usage:** ~2-3 GB RAM

#### Optimization Strategies

**1. Model Caching:**

```python
# Load model once, reuse for all requests
model = load_model_at_startup()

@app.route('/predict')
def predict():
    # Reuse cached model
    result = model.predict(data)
```

**2. Batching:**

```python
# Process multiple predictions together
def predict_batch(texts):
    encoded = tokenizer(texts, padding=True, truncation=True)
    predictions = model(encoded)
    return predictions
```

**3. Model Quantization:**

```python
# Reduce model size and improve speed
import tensorflow as tf

converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()
```

**4. Caching Predictions:**

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def predict_cached(text_hash):
    return predict(text)
```

---

### 8. Deployment Architecture

#### Development

```
Local Machine
├── Flask Dev Server (port 5000)
├── Python 3.8+
└── Direct file access
```

#### Production (Recommended)

```
┌─────────────────────────────────────┐
│         Load Balancer               │
│         (NGINX/AWS ALB)             │
└──────────────┬──────────────────────┘
               │
    ┌──────────┼──────────┐
    │          │          │
┌───▼───┐  ┌──▼────┐  ┌──▼────┐
│ App   │  │ App   │  │ App   │
│Server │  │Server │  │Server │
│   1   │  │   2   │  │   3   │
└───┬───┘  └───┬───┘  └───┬───┘
    │          │          │
    └──────────┼──────────┘
               │
┌──────────────▼──────────────────────┐
│      Shared File System              │
│      (Model Weights, Data)           │
└─────────────────────────────────────┘
```

**Recommended Stack:**

- **Web Server:** Gunicorn/Waitress
- **Reverse Proxy:** NGINX
- **Container:** Docker
- **Orchestration:** Kubernetes/Docker Compose
- **Cloud:** AWS/GCP/Azure

---

### 9. Scalability Considerations

#### Horizontal Scaling

```python
# Use multiple worker processes
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

**Challenges:**

- Each worker loads model (~2GB RAM each)
- 4 workers = ~8GB total RAM

**Solutions:**

- Use model serving frameworks (TensorFlow Serving)
- Separate inference service from web service
- Use GPU for faster inference

#### Microservices Architecture

```
┌──────────────┐      ┌──────────────┐
│  Web Service │─────→│  ML Service  │
│   (Flask)    │      │   (TF Serving)│
└──────────────┘      └──────────────┘
       │                     │
       ↓                     ↓
┌──────────────┐      ┌──────────────┐
│   Database   │      │ Model Store  │
│   (Results)  │      │   (Weights)  │
└──────────────┘      └──────────────┘
```

---

### 10. Monitoring & Logging

#### Recommended Tools

```python
import logging
from prometheus_flask_exporter import PrometheusMetrics

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add metrics
metrics = PrometheusMetrics(app)

@app.route('/predict')
def predict():
    logger.info(f"Prediction request received")
    start_time = time.time()

    result = make_prediction(data)

    duration = time.time() - start_time
    logger.info(f"Prediction completed in {duration}s")

    return result
```

**Metrics to Track:**

- Request count
- Response time
- Error rate
- Model inference time
- Memory usage
- CPU usage

---

## Technology Decisions

### Why BERT?

**Advantages:**

- State-of-the-art NLP performance
- Pre-trained on massive corpus
- Captures bidirectional context
- Proven effectiveness on text classification

**Alternatives Considered:**

- LSTM: Lower accuracy (16.9% vs 79%)
- GPT-2: Unidirectional, overkill for classification
- FastText: Lacks context understanding
- Traditional ML: Too simple for personality prediction

### Why Flask?

**Advantages:**

- Lightweight and simple
- Python ecosystem compatibility
- Easy integration with ML models
- Good for prototyping

**Alternatives:**

- FastAPI: Better for production APIs
- Django: Too heavy for this use case
- Express.js: Would require model conversion

### Why Client-Side Rendering?

**Advantages:**

- Simple deployment
- No complex build process
- Direct template control

**Trade-offs:**

- SEO not critical for this app
- Could migrate to React/Vue later if needed

---

## Future Architecture Enhancements

1. **Microservices:** Separate ML inference service
2. **Async Processing:** Use Celery for background predictions
3. **Caching Layer:** Redis for prediction caching
4. **API Gateway:** Kong/AWS API Gateway for rate limiting
5. **Containerization:** Docker + Kubernetes
6. **CI/CD:** GitHub Actions for automated deployment
7. **Monitoring:** Grafana + Prometheus stack

---

**Last Updated:** January 2026  
**Version:** 2.0
