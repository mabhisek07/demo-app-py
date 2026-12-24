from flask import Flask

app = Flask(__name__)

def get_name():
    return "My name is Abhisek Mishra"

@app.route("/")
def hello():
    return "Hello, World!<br>" + get_name() + "<br>I am learning DevOps"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
