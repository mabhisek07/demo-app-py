import psycopg
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def query(sql, params=()):
    # connection settings come from PG* environment variables
    with psycopg.connect() as con:
        con.execute("CREATE TABLE IF NOT EXISTS entries "
                    "(id SERIAL PRIMARY KEY, name TEXT, message TEXT)")
        cur = con.execute(sql, params)
        return cur.fetchall() if cur.description else []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/entries", methods=["POST"])
def entries():
    data = request.get_json()
    query("INSERT INTO entries (name, message) VALUES (%s, %s)",
          (data["name"], data["message"]))
    return jsonify({"status": "saved"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
