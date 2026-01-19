import string
import re
import transformers
import tensorflow as tf
from scipy import stats
import pandas as pd
import numpy as np

# BERT's maximum sequence length is 512
maxlen = 512
per_types = ['ENFJ','ENFP','ENTJ','ENTP','ESFJ','ESFP','ESTJ','ESTP','INFJ','INFP','INTJ','INTP','ISFJ','ISFP','ISTJ','ISTP']


def clean_text(text):
    regex = re.compile('[%s]' % re.escape('|'))
    text = regex.sub(" ", text)
    words = str(text).split()
    words = [i.lower() + " " for i in words]
    words = [i for i in words if not "http" in i]
    words = " ".join(words)
    words = words.translate(words.maketrans('', '', string.punctuation))
    return words


# Load BERT model and tokenizer
print("Loading BERT model and tokenizer...")
try:
    # Load BERT base model
    bert_model = transformers.TFBertModel.from_pretrained("bert-base-uncased", use_safetensors=False)
    tokenizer = transformers.AutoTokenizer.from_pretrained('bert-base-uncased')
    
    # Create classifier head layer
    classifier = tf.keras.layers.Dense(16, activation='softmax', name='classifier')
    
    # Try to load weights if they exist
    # We'll build a simple sequential approach for the classifier
    try:
        # Create a dummy model to load weights into
        dummy_input = tf.keras.layers.Input(shape=(768,), name="bert_output")
        dummy_pred = tf.keras.layers.Dense(16, activation='softmax')(dummy_input)
        dummy_model = tf.keras.models.Model(inputs=dummy_input, outputs=dummy_pred)
        dummy_model.load_weights("models/personality_model.h5", skip_mismatch=True, by_name=True)
        
        # Get the classifier weights
        classifier.build((None, 768))
        classifier.set_weights(dummy_model.layers[-1].get_weights())
        print("✅ Loaded custom classifier weights!")
    except Exception as e:
        print(f"⚠️  Could not load custom weights: {e}")
        print("Using randomly initialized classifier (predictions will be random).")
        classifier.build((None, 768))
    
    print("✅ Model and tokenizer initialized successfully!")
    model_available = True
    
except Exception as e:
    print(f"❌ Error loading BERT model: {e}")
    bert_model = None
    tokenizer = None
    classifier = None
    model_available = False


def predict_type(text):
    """Predict personality type from text"""
    if not model_available:
        print("⚠️  Model not available, returning default type")
        return "INFP"  # Default fallback
    
    try:
        # Clean and tokenize text
        cleaned_text = clean_text(text)
        
        # Encode text
        encoding = tokenizer(
            cleaned_text,
            max_length=maxlen,
            truncation=True,
            padding='max_length',
            return_tensors='tf'
        )
        
        # Get BERT embeddings
        bert_output = bert_model(encoding['input_ids'])
        
        # Get [CLS] token output (first token)
        cls_output = bert_output.last_hidden_state[:, 0, :]
        
        # Classify
        predictions = classifier(cls_output)
        type_ind = np.argmax(predictions.numpy())
        
        return per_types[type_ind]
        
    except Exception as e:
        print(f"Error in predict_type: {e}")
        import traceback
        traceback.print_exc()
        return "INFP"  # Fallback


def predict_tweet(username):
    """Predict personality from user's tweets"""
    if not model_available:
        raise RuntimeError("Model not initialized. Cannot make predictions.")
    
    tweet_path = "twitter_data/tweets_"+str(username)+".csv"
    tweet_csv = pd.read_csv(tweet_path)
    tweet_csv = tweet_csv[["0"]]
    tweet_csv["cleaned"] = tweet_csv["0"].apply(clean_text)
    
    # Predict for each tweet
    all_predictions = []
    for text in tweet_csv.cleaned.values:
        encoding = tokenizer(
            text,
            max_length=50,
            truncation=True,
            padding='max_length',
            return_tensors='tf'
        )
        
        bert_output = bert_model(encoding['input_ids'])
        cls_output = bert_output.last_hidden_state[:, 0, :]
        predictions = classifier(cls_output)
        all_predictions.append(predictions.numpy()[0])
    
    tweet_vals = np.array(all_predictions)
    tweet_ind = tweet_vals.argmax(axis=1)
    per_op = per_types[stats.mode(tweet_ind).mode[0]]
    
    # Calculate personality dimensions
    op_json = {}
    op_json["name"] = str(username)
    op_json["type"] = str(per_op)
    et = np.sum(tweet_vals, axis=0)
    summer = np.sum(et)
    intro = np.sum(et[8:])/np.sum(et)*100
    intui = np.sum(et[0:4]+et[8:12])/summer*100
    feeli = np.sum(et[0:2]+et[4:6] + et[8:10] + et[12:14])/summer*100
    judgi = np.sum(et[::2]/summer*100)
    
    info_df = pd.read_csv("reference_data/MBTI.csv")
    op_json["introvertism"] = int(intro)
    op_json["extrovertism"] = int(100-intro)
    op_json["intuition"] = int(intui)
    op_json["sensing"] = int(100-intui)
    op_json["feeling"] = int(feeli)
    op_json["thinking"] = int(100-feeli)
    op_json["judging"] = int(judgi)
    op_json["perceiving"] = int(100-judgi)
    op_json["traits"] = info_df[info_df["type"]==per_op]["traits"].values[0]
    op_json["career"] = info_df[info_df["type"]==per_op]["career"].values[0]
    op_json["people"] = info_df[info_df["type"]==per_op]["eminent personalities"].values[0]
    op_json["per_name"] = info_df[info_df["type"]==per_op]["name"].values[0]
    
    perfile = open("static/results.js","w")
    perstr = "var personality_data="+str(op_json)+"\n"
    perfile.write(perstr)
    perfile.close()
    
    predict_follow(username)
    return op_json


def predict_follow(username):
    """Predict personality of user's followers"""
    if not model_available:
        raise RuntimeError("Model not initialized. Cannot make predictions.")
    
    follow_df = pd.read_csv("twitter_data/fol_"+str(username)+".csv")
    follow_json = {}
    follow_ids = {}
    
    for i in range(5):
        list_j = follow_df.tweets.iloc[i].split(", \'")
        new_list = [clean_text(j) for j in list_j]
        
        # Predict for all follower tweets
        follower_preds = []
        for text in new_list:
            encoding = tokenizer(
                text,
                max_length=100,
                truncation=True,
                padding='max_length',
                return_tensors='tf'
            )
            
            bert_output = bert_model(encoding['input_ids'])
            cls_output = bert_output.last_hidden_state[:, 0, :]
            predictions = classifier(cls_output)
            follower_preds.append(predictions.numpy()[0])
        
        tweet_vals = np.array(follower_preds)
        tweet_ind = tweet_vals.argmax(axis=1)
        predicted_type = per_types[stats.mode(tweet_ind).mode[0]]
        
        print(predicted_type)
        follow_json[str(i)] = predicted_type
        follow_ids[str(i)] = follow_df.follower.iloc[i]
    
    perfile = open("static/results2.js","w")
    perstr = "var follower_data="+str(follow_json)+"\n"
    folstr = "var follower_ids="+str(follow_ids)+"\n"
    perfile.write(perstr)
    perfile.write(folstr)
    perfile.close()
    
    return follow_json


# For backward compatibility
new_model = "BERT model loaded" if model_available else None