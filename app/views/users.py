"""Nutzer-Endpunkte."""
from flask import Blueprint, request, render_template_string

from .. import db

bp = Blueprint("users", __name__)


@bp.route("/users")
def search():
    name = request.args.get("name", "")
    return {"results": db.find_user(name)}


@bp.route("/users/greet")
def greet():
    name = request.args.get("name", "Gast")
    # Server-Side Template Injection: User-Eingabe direkt gerendert
    return render_template_string("Hallo " + name + "!")


@bp.route("/users/score")
def score():
    # Code-Injection: eval auf User-Eingabe
    return str(eval(request.args.get("expr", "0")))
