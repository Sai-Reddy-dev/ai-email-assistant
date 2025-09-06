import json
from textblob import TextBlob
import re

# Load dummy emails
def load_emails():
    with open("data/emails.json", "r") as f:
        return json.load(f)

# Filter only support-related emails
def filter_emails(emails):
    keywords = ["support", "query", "request", "help"]
    return [
        email for email in emails
        if any(kw.lower() in email["subject"].lower() for kw in keywords)
    ]

# Sentiment Analysis
def analyze_sentiment(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0.1:
        return "Positive"
    elif analysis.sentiment.polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Priority detection
def detect_priority(text):
    urgent_words = ["immediately", "urgent", "cannot access", "asap", "critical"]
    return "Urgent" if any(word in text.lower() for word in urgent_words) else "Not urgent"

# Extract contact info (phone, alt email)
def extract_info(text):
    phone_match = re.findall(r"\+?\d[\d -]{8,}\d", text)
    email_match = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)
    return {
        "phones": phone_match,
        "emails": email_match
    }

# Dummy AI reply generator
def generate_reply(email):
    sentiment = analyze_sentiment(email["body"])
    priority = detect_priority(email["body"])
    reply = f"Hello {email['sender']},\n\n"
    if priority == "Urgent":
        reply += "We understand your concern and our team is already looking into it with top priority. "
    else:
        reply += "Thank you for reaching out. "
    if sentiment == "Negative":
        reply += "We’re sorry for the inconvenience caused. "
    reply += "Our support team will get back to you soon.\n\nBest regards,\nSupport Team"
    return reply
