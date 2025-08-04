import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download NLTK data (if not already present)
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

def clean_resume_text(text):
    """
    Removes useless noise from resume text:
    - URLs, emails, special chars
    - Numbers, stopwords (like 'and', 'the')
    - Converts words to root form (e.g., 'running' → 'run')
    """
    # Step 1: Remove URLs, emails, and weird symbols
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\S+@\S+', '', text)  # Emails
    text = re.sub(r'[^\w\s]', '', text)  # Punctuation

    # Step 2: Remove numbers (years, phone numbers)
    text = re.sub(r'\d+', '', text)

    # Step 3: Tokenize and remove stopwords
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text.lower())
    filtered_text = [word for word in word_tokens if word not in stop_words]

    # Step 4: Lemmatize (convert to root words)
    lemmatizer = WordNetLemmatizer()
    lemmatized_text = [lemmatizer.lemmatize(word) for word in filtered_text]

    return ' '.join(lemmatized_text)

def parse_resume(resume_text):
    """
    Main function: Takes raw resume text → returns cleaned, parsed keywords.
    """
    cleaned_text = clean_resume_text(resume_text)
    return cleaned_text.split()  # Return list of keywords