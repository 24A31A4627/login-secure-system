from flask import Flask, request
import bcrypt

app = Flask(__name__)

users = {}

@app.route("/")
def home():
    return """
    <h2>Secure Login System</h2>

    <h3>Register</h3>
    <form action="/register" method="post">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Register">
    </form>

    <h3>Login</h3>
    <form action="/login" method="post">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    """

@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    password = request.form["password"].encode("utf-8")

    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    users[username] = hashed

    return "Registration Successful!"

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"].encode("utf-8")

    if username in users and bcrypt.checkpw(password, users[username]):
        return "Login Successful!"
    else:
        return "Invalid Username or Password!"

if __name__ == "__main__":
    app.run(debug=True)