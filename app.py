import logging
import sqlite3
from sys import stdout

from flask import (
    Flask,
    flash,
    json,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)
from werkzeug.exceptions import abort

from init_db import connection

conn_count = 0
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)
stdout_handler = logging.StreamHandler(stdout)
logger.addHandler(stdout_handler)


# Function to get a database connection.
# This function connects to database with the name `database.db`
def get_db_connection():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    global conn_count
    conn_count += 1
    return connection


# Function to get a post using its ID
def get_post(post_id):
    connection = get_db_connection()
    post = connection.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
    connection.close()
    if post is not None:
        logger.info(f'Article "{post["title"]}" retrieved!')
    return post


# Define the Flask application
app = Flask(__name__)
app.config["SECRET_KEY"] = "your secret key"


# Define the main route of the web application
@app.route("/")
def index():
    connection = get_db_connection()
    posts = connection.execute("SELECT * FROM posts").fetchall()
    connection.close()
    return render_template("index.html", posts=posts)


# Define how each individual article is rendered
# If the post ID is not found a 404 page is shown
@app.route("/<int:post_id>")
def post(post_id):
    post = get_post(post_id)
    if post is None:
        logger.info(f'No post with id: "{post_id}" found')
        return render_template("404.html"), 404
    else:
        return render_template("post.html", post=post)


# Define the About Us page
@app.route("/about")
def about():
    logger.info("About us accessed")
    return render_template("about.html")


# Define the health endpoint
@app.route("/healthz")
def health():
    try:
        get_db_connection()
        return jsonify({"result": "OK - healthy"}), 200
    except Exception:
        return jsonify({"result": "ERROR - unhealthy"}), 500


# Define the metrics endpoint
@app.route("/metrics")
def metrics():
    post_count: int = 0
    connection = get_db_connection()
    post_count = connection.execute("SELECT COUNT(id) FROM posts").fetchone()[0]
    connection.close()
    return jsonify({"db_connection_count": conn_count, "post_count": post_count}), 200


# Define the post creation functionality
@app.route("/create", methods=("GET", "POST"))
def create():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        if not title:
            flash("Title is required!")
        else:
            connection = get_db_connection()
            connection.execute(
                "INSERT INTO posts (title, content) VALUES (?, ?)", (title, content)
            )
            connection.commit()
            connection.close()
            logger.info(f'Article "{title}" created!')
            return redirect(url_for("index"))

    return render_template("create.html")


# start the application on port 3111
if __name__ == "__main__":
    app.run(host="0.0.0.0", port="3111")
