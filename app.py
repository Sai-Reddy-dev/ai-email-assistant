from flask import Flask, render_template_string
from helpers import load_emails, filter_emails, analyze_sentiment, detect_priority, extract_info, generate_reply

app = Flask(__name__)

@app.route("/")
def index():
    # Load and process emails
    emails = load_emails()
    filtered = filter_emails(emails)

    processed_emails = []
    for email in filtered:
        sentiment = analyze_sentiment(email["body"])
        priority = detect_priority(email["body"])
        info = extract_info(email["body"])
        reply = generate_reply(email)

        processed_emails.append({
            "sender": email["sender"],
            "subject": email["subject"],
            "body": email["body"],
            "date": email["date"],
            "sentiment": sentiment,
            "priority": priority,
            "info": info,
            "reply": reply
        })

    # Simple HTML dashboard
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Email Assistant</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; background: #f9f9f9; }
            h1 { color: #333; }
            .email { background: white; padding: 15px; margin-bottom: 15px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
            .urgent { border-left: 6px solid red; }
            .not-urgent { border-left: 6px solid green; }
            .meta { font-size: 14px; color: #555; }
            pre { background: #f4f4f4; padding: 10px; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h1>📧 AI Email Assistant Dashboard</h1>
        {% for email in emails %}
        <div class="email {% if email.priority == 'Urgent' %}urgent{% else %}not-urgent{% endif %}">
            <p><b>From:</b> {{ email.sender }}</p>
            <p><b>Subject:</b> {{ email.subject }}</p>
            <p><b>Date:</b> {{ email.date }}</p>
            <p><b>Body:</b> {{ email.body }}</p>
            <p class="meta"><b>Sentiment:</b> {{ email.sentiment }} | <b>Priority:</b> {{ email.priority }}</p>
            <p class="meta"><b>Extracted Info:</b> {{ email.info }}</p>
            <p><b>Suggested Reply:</b></p>
            <pre>{{ email.reply }}</pre>
        </div>
        {% endfor %}
    </body>
    </html>
    """
    return render_template_string(html, emails=processed_emails)

if __name__ == "__main__":
    app.run(debug=True)
