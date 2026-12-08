
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Flask + GitHub!</h1>
    <p>My first GitHub project.</p>
    """

@app.route("/about")
def about():
    return "<h2>This is About Page</h2>"

@app.route("/contact")
def contact():
    return "<h1>Contact Page 111</h1>"

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
