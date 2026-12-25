import os
import click
import psycopg
from flask import Flask, request, jsonify, render_template, session, redirect
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]

TOOLS = [
    ("Linux", "linux/linux-original"), ("Git", "git/git-original"),
    ("GitHub", "github/github-original"), ("GitLab", "gitlab/gitlab-original"),
    ("Jenkins", "jenkins/jenkins-original"), ("Docker", "docker/docker-original"),
    ("Kubernetes", "kubernetes/kubernetes-original"), ("Ansible", "ansible/ansible-original"),
    ("AWS", "amazonwebservices/amazonwebservices-original-wordmark"),
    ("PostgreSQL", "postgresql/postgresql-original"), ("Python", "python/python-original"),
]


def query(sql, params=()):
    with psycopg.connect() as con:
        con.execute("CREATE TABLE IF NOT EXISTS users "
                    "(username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)")
        cur = con.execute(sql, params)
        return cur.fetchall() if cur.description else []


@app.cli.command("add-user")
@click.argument("username")
@click.password_option()
def add_user(username, password):
    """Create a user, or reset the password of an existing one."""
    query("INSERT INTO users VALUES (%s, %s) ON CONFLICT (username) "
          "DO UPDATE SET password_hash = EXCLUDED.password_hash",
          (username, generate_password_hash(password)))
    click.echo(f"Saved user {username}")


@app.route("/")
def login_page():
    return render_template("login.html", tools=TOOLS)


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip()
    rows = query("SELECT password_hash FROM users WHERE username = %s", (username,))
    if rows and check_password_hash(rows[0][0], str(data.get("password", ""))):
        session["user"] = username
        return jsonify(ok=True)
    return jsonify(ok=False), 401


@app.route("/welcome")
def welcome():
    if "user" not in session:
        return redirect("/")
    return render_template("welcome.html", username=session["user"])


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
