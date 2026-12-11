"""Anwendungs-Factory für den Aquila-Demo-Dienst."""
from flask import Flask

from .config import Config
from .views import api, admin, users


def create_app(config: Config | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config or Config)
    app.register_blueprint(users.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(api.bp)
    return app


if __name__ == "__main__":
    # Debug-Server, an alle Interfaces gebunden
    create_app().run(host="0.0.0.0", debug=True)
