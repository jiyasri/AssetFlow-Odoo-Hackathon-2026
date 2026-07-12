from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("asset-login.html")

@app.route("/booking")
def booking():
    return render_template("asset-booking.html")

@app.route("/register")
def register():
    return render_template("asset-register.html")

@app.route("/department")
def department():
    return render_template("asset-dep.html")

if __name__ == "__main__":
    app.run(debug=True)