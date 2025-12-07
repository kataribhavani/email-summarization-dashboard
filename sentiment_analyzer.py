from textblob import TextBlob
from typing import Dict, List

def analyze_sentiment(text: str) -> str:
    """
    Analyze sentiment of text and return classification.
    Returns: 'positive', 'neutral', or 'negative'
    """
    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    except Exception as e:
        print(f"Error analyzing sentiment: {e}")
        return 'neutral'  # Fallback to neutral on error

def calculate_sentiment_distribution(emails: List[Dict]) -> Dict:
    """
    Calculate sentiment distribution across all emails.
    Returns counts of positive, neutral, and negative sentiments.
    """
    if not emails:
        return {
            'positive': 0,
            'neutral': 0,
            'negative': 0
        }
    
    sentiment_counts = {
        'positive': 0,
        'neutral': 0,
        'negative': 0
    }
    
    for email in emails:
        body = email.get('body', '')
        sentiment = analyze_sentiment(body)
        email['sentiment'] = sentiment
        sentiment_counts[sentiment] += 1
    
    return sentiment_counts
