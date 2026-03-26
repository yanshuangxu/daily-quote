
import random
from flask import Flask, render_template

app = Flask(__name__)

quotes = [
    {
        "text": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs"
    },
    {
        "text": "Strive not to be a success, but rather to be of value.",
        "author": "Albert Einstein"
    },
    {
        "text": "The mind is everything. What you think you become.",
        "author": "Buddha"
    },
    {
        "text": "The best way to predict the future is to create it.",
        "author": "Peter Drucker"
    },
    {
        "text": "Your time is limited, don't waste it living someone else's life.",
        "author": "Steve Jobs"
    },
    {
        "text": "The only impossible journey is the one you never begin.",
        "author": "Tony Robbins"
    }
]

@app.route("/")
def index():
    quote = random.choice(quotes)
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
