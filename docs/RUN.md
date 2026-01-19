# How to Run TypeSense AI

This guide provides step-by-step instructions for setting up and running the TypeSense AI personality prediction application.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package manager (usually comes with Python)
- **Git** (optional) - For version control

## Quick Start Guide

### Step 1: Download Model Weights

The BERT model requires pre-trained weights that are too large to include in the repository.

1. Download the model file from Google Drive:
   - [BERT_base_model.h5](https://drive.google.com/file/d/1u2aKcmZsZZO0z8tNexbEo252cQti-lXo/view?usp=sharing)

2. Create the models directory and place the file:

   ```bash
   # Navigate to the server folder
   cd server

   # Create models directory if it doesn't exist
   mkdir models

   # Move the downloaded .h5 file to server/models/
   # The file should be at: server/models/BERT_base_model.h5
   ```

### Step 2: Install Dependencies

Navigate to the server directory and install required Python packages:

```bash
cd server
pip install -r requirements.txt
```

**Note:** You can use a virtual environment if you prefer:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

### Step 3: Start the Flask Server

Run the Flask application:

```bash
flask run
```

**Alternative method:**

```bash
python app.py
```

### Step 4: Wait for Model Loading

⏱️ **Important:** The BERT model takes approximately **15-20 seconds** to load when you first start the server.

You'll see messages like:

```
Loading BERT model and tokenizer...
✅ Model and tokenizer initialized successfully!
* Running on http://127.0.0.1:5000
```

### Step 5: Access the Application

Once the server is running, open your web browser and navigate to:

```
http://127.0.0.1:5000/
```

or

```
http://localhost:5000/
```

## Using the Application

### Text-Based Personality Prediction

1. **On the Homepage:**
   - You'll see a large text input area
   - Enter at least 50 characters of text (the more, the better for accuracy)
   - Click on sample buttons to try pre-written examples

2. **Click "Analyze My Personality":**
   - The AI will analyze your text
   - Wait a few seconds for processing

3. **View Your Results:**
   - Your MBTI personality type will be displayed (e.g., INTJ, ENFP)
   - See the four MBTI dimensions breakdown
   - Click through to the dashboard for more details

### Twitter-Based Prediction (Optional)

> ⚠️ **Note:** Twitter-based prediction requires Twitter API credentials and has some compatibility issues with newer Tweepy versions.

If you want to enable Twitter functionality:

1. Create a `.env` file in the `server` directory
2. Add your Twitter API credentials:
   ```env
   CONSUMER_KEY=your_consumer_key
   CONSUMER_SECRET=your_consumer_secret
   ACCESS_TOKEN=your_access_token
   ACCESS_TOKEN_SECRET=your_access_token_secret
   ```
3. Visit `/tweet_pred` endpoint to use Twitter handle prediction

## Available Endpoints

| Endpoint       | Method | Description                                     |
| -------------- | ------ | ----------------------------------------------- |
| `/`            | GET    | Homepage with text-based personality prediction |
| `/predict`     | POST   | API endpoint for text prediction                |
| `/tweet_pred`  | GET    | Dashboard for Twitter predictions               |
| `/tweet_pred`  | POST   | Predict personality from Twitter handle         |
| `/follow_pred` | POST   | Predict from followers data                     |
| `/results`     | GET    | Research results and model metrics              |

## Troubleshooting

### Model Not Loading

**Problem:** Server starts but model doesn't load or takes too long

**Solution:**

- Ensure the `.h5` file is in `server/models/` directory
- Check that you have enough RAM (model requires ~2GB)
- Wait up to 30 seconds for initial load

### Port Already in Use

**Problem:** Error: "Address already in use"

**Solution:**

```bash
# On Windows, find and kill the process
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# On macOS/Linux
lsof -ti:5000 | xargs kill -9
```

### Missing Dependencies

**Problem:** Import errors when starting the server

**Solution:**

```bash
pip install -r requirements.txt --upgrade
```

### TensorFlow Warnings

**Problem:** TensorFlow shows warnings about oneDNN or other optimizations

**Solution:** These warnings are normal and can be ignored. To suppress them:

```bash
# Windows
set TF_CPP_MIN_LOG_LEVEL=2
flask run

# macOS/Linux
TF_CPP_MIN_LOG_LEVEL=2 flask run
```

## Stopping the Server

To stop the Flask server:

- Press `Ctrl + C` in the terminal where the server is running

## Performance Tips

1. **First Request Delay:** The first prediction after starting the server may take longer due to model initialization
2. **Optimal Text Length:** For best results, provide at least 100-200 characters of text
3. **RAM Usage:** The application uses approximately 2-3GB of RAM when running

## Development Mode

The server runs in development mode by default. For production deployment, consider using:

- **Gunicorn** (Linux/macOS):

  ```bash
  gunicorn -w 4 -b 0.0.0.0:5000 app:app
  ```

- **Waitress** (Windows):
  ```bash
  pip install waitress
  waitress-serve --listen=0.0.0.0:5000 app:app
  ```

## Next Steps

- Read [DOCUMENTATION.md](./DOCUMENTATION.md) for detailed project information
- Check [API.md](./API.md) for API endpoint documentation
- See [ARCHITECTURE.md](./ARCHITECTURE.md) for technical architecture details

## Need Help?

If you encounter any issues not covered here, please check:

1. The main [README.md](../README.md) in the project root
2. The full documentation in the `docs` folder
3. Ensure all prerequisites are properly installed
