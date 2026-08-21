from flask import Flask, request,Response, url_for, redirect,session

app = Flask(__name__)
app.secret_key = "superscret"

@app.route('/', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form.get("Username")
        password = request.form.get("Password")
        if user == "admin" and password == "123":
            session["user"] = user
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid Credentials Try again")

    return '''
    <div>
        <h2>Login</h2>
        <form method = "post">
        Username : <input type = "text" name = "Username"><br><br>
        password : <input type = "text" name = "Password"><br><br>
        <button type = "submit">login</button>
        </form>
    </div>
        '''
@app.route("/welcome")
def welcome():
    if "user" in session:
        return f'''
            <div>
                <h2>Welcome, {session["user"]}!</h2>
                <a href = {url_for("logout")}>Logout</a>
            </div>
    '''
    return redirect(url_for("login"))


@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == '__main__':
    app.run(debug=True)