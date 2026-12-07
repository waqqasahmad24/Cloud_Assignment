from flask import Flask, render_template

# Create the Flask application.
app = Flask(__name__)

# Sample student records (no database is needed for this lab).
students = [
    {"id": 1, "name": "Ali Khan", "program": "BS Computer Science", "semester": 5},
    {"id": 2, "name": "Sara Ahmed", "program": "BS Software Engineering", "semester": 3},
    {"id": 3, "name": "Usman Malik", "program": "BS Information Technology", "semester": 7},
]

# This route opens the homepage.
@app.route("/")
def home():
    return render_template("index.html", students=students)


# Run the app locally when this file is executed directly.
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
