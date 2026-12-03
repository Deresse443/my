
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>My First Website</title>
    </head>
    <body style="font-family: Arial; text-align: center; margin-top: 100px;">
        <h1>Welcome to E-Commerce Mall!</h1>
        <h2>My first Python Flask application</h2>
        <p>My website is running successfully.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    print("Starting E-Commerce Mall...")
    app.run(host="127.0.0.1", port=5000, debug=True)
