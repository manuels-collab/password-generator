from flask import Blueprint, render_template, request
import random
import string

main = Blueprint("main", __name__, url_prefix="/")

@main.route("/", methods=['GET', 'POST'])
def index():
    password = ''

    if request.method == 'POST':
        length = int(request.form.get("length"))

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
    return render_template("index.html", password=password)