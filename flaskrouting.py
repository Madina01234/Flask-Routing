from flask import Flask

app = Flask(__name__)


skills = [
    "Python",
    "HTML",
    "CSS",
    "JavaScript",
    "Flask"
]


students = {
    1: "Murad",
    2: "Leyla",
    3: "Aysel",
    4: "Aysu",
    5: "Elcan"
}


@app.route("/")
def home():
    return "Welcome to My Portfolio!"


@app.route("/about")
def about():
    return """
    <h2>About Me</h2>
    <p>My name is Madina, I am a Finance student who is learning programming and web development.</p>
    """


@app.route("/skills")
def show_skills():
    result = "<h2>My Skills</h2>"
    for skill in skills:
        result += f"<p>{skill}</p>"
    return result


@app.route("/profile/<username>")
def profile(username):
    return f"Welcome {username}!"


@app.route("/student/<int:id>")
def student(id):
    if id in students:
        return f"Student ID: {id}<br>Name: {students[id]}"
    else:
        return "Student Not Found"


@app.route("/sum/<int:a>/<int:b>")
def sum_numbers(a, b):
    return f"The sum of {a} and {b} is {a + b}"


if __name__ == "__main__":
    app.run(debug=True)