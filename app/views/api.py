"""JSON/YAML-API."""
import yaml
from flask import Blueprint, request

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.route("/config", methods=["POST"])
def load_config():
    # Unsicheres YAML-Laden (kann beliebige Objekte erzeugen)
    return {"config": yaml.load(request.get_data())}
