import re
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Initialize VADER (for sentiment analysis)
nltk.download('vader_lexicon')
analyzer = SentimentIntensityAnalyzer()

# Confidence Keywords (Custom Rules)
HIGH_CONFIDENCE_WORDS = {'led', 'managed', 'architected', 'optimized', 'solved', 'created', 'developed', 'designed', 'implemented'}
LOW_CONFIDENCE_WORDS = {'assisted', 'helped', 'participated', 'shadowed', 'observed', 'supported', 'learned'}

def check_confidence(resume_text):
    """
    Analyzes confidence level based on language patterns and sentiment.
    Returns a score from 0-100.
    """
    if not resume_text:
        return 50  # Neutral score for empty text
    
    text = resume_text.lower()
    words = text.split()
    
    # Base sentiment analysis
    sentiment_scores = analyzer.polarity_scores(resume_text)
    base_score = max(0, sentiment_scores['compound'] * 50 + 50)  # Convert to 0-100 scale
    
    # Confidence modifiers
    confidence_boost = 0
    confidence_penalty = 0
    
    # Check for high confidence words
    high_conf_count = sum(1 for word in HIGH_CONFIDENCE_WORDS if word in text)
    confidence_boost += high_conf_count * 5
    
    # Check for low confidence words
    low_conf_count = sum(1 for word in LOW_CONFIDENCE_WORDS if word in text)
    confidence_penalty += low_conf_count * 3
    
    # Achievement indicators
    if any(indicator in text for indicator in ['achieved', 'increased', 'improved', 'reduced']):
        confidence_boost += 10
    
    # Leadership indicators
    if any(indicator in text for indicator in ['team', 'lead', 'manage', 'coordinate']):
        confidence_boost += 8
    
    # Calculate final score
    final_score = base_score + confidence_boost - confidence_penalty
    return min(100, max(0, int(final_score)))

def check_confidence(resume_text):
    """
    Analyzes resume text and returns:
    - Confidence score (0-100)
    - Sentiment label (High/Medium/Low)
    """
    # Step 1: Check for Power Words (High/Low Confidence)
    power_word_score = 0
    words = re.findall(r'\b\w+\b', resume_text.lower())

    for word in words:
        if word in HIGH_CONFIDENCE_WORDS:
            power_word_score += 2  # Strong boost
        elif word in LOW_CONFIDENCE_WORDS:
            power_word_score -= 1  # Negative impact

    # Step 2: Sentiment Analysis (VADER)
    sentiment = analyzer.polarity_scores(resume_text)
    compound_score = sentiment['compound']  # Range: -1 (negative) to +1 (positive)

    # Step 3: Calculate Final Confidence Score (0-100)
    base_score = 50  # Neutral starting point
    adjusted_score = base_score + (compound_score * 20) + (power_word_score * 5)
    confidence_score = max(0, min(100, adjusted_score))  # Clamp between 0-100

    # Step 4: Assign Label
    if confidence_score >= 70:
        sentiment_label = "High"
    elif confidence_score >= 40:
        sentiment_label = "Medium"
    else:
        sentiment_label = "Low"

    return {
        'score': round(confidence_score),
        'sentiment': sentiment_label,
        'power_words': {
            'high': [w for w in words if w in HIGH_CONFIDENCE_WORDS],
            'low': [w for w in words if w in LOW_CONFIDENCE_WORDS]
        }
    }
"""
Sentiment and Confidence Analysis Module
"""
from textblob import TextBlob
import re

def check_confidence(resume_text):
    """
    Analyze confidence level in resume text.
    Returns confidence score from 0-100.
    """
    if not resume_text:
        return 50  # Neutral score
    
    # Convert to lowercase for analysis
    text = resume_text.lower()
    
    # Confidence indicators
    strong_words = ['led', 'managed', 'created', 'developed', 'implemented', 'achieved', 
                   'improved', 'increased', 'designed', 'built', 'established', 'launched']
    
    weak_words = ['assisted', 'helped', 'participated', 'contributed', 'involved', 
                 'supported', 'worked on', 'was part of']
    
    # Count strong vs weak indicators
    strong_count = sum(1 for word in strong_words if word in text)
    weak_count = sum(1 for word in weak_words if word in text)
    
    # Use TextBlob for sentiment analysis
    blob = TextBlob(resume_text)
    sentiment_score = blob.sentiment.polarity  # Range: -1 to 1
    
    # Calculate base confidence (50-100 scale)
    base_confidence = 50
    
    # Adjust based on strong/weak words
    if strong_count > weak_count:
        base_confidence += min(strong_count * 10, 30)
    elif weak_count > strong_count:
        base_confidence -= min(weak_count * 5, 20)
    
    # Adjust based on sentiment (positive = more confident)
    sentiment_adjustment = sentiment_score * 20
    
    # Final confidence score
    confidence = base_confidence + sentiment_adjustment
    
    # Ensure it's within 0-100 range
    confidence = max(0, min(100, int(confidence)))
    
    return confidence
