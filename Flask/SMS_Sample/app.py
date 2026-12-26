from flask import Flask, render_template

# Create Flask application
app = Flask(__name__)


# Show the Student Management System page
@app.route("/")
def index():
    return render_template("index.html")


# Run on port 5001, which main.py allows through CORS
if __name__ == "__main__":
    app.run(port=5001, debug=True)
