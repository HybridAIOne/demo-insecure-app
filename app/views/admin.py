"""Admin-Endpunkte (Diagnose, Import)."""
import pickle
import subprocess

from flask import Blueprint, request

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    # Command-Injection: Shell mit User-Eingabe
    return subprocess.check_output("ping -c1 " + host, shell=True)


@bp.route("/import", methods=["POST"])
def import_state():
    # Unsichere Deserialisierung
    return str(pickle.loads(request.get_data()))
