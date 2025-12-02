from flask import Blueprint, jsonify, request
from flask_login import login_required

from app.models import Connector, db

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/connectors", methods=["GET", "POST"])
@login_required
def connectors():
    if request.method == "POST":
        data = request.get_json()
        connector = Connector(
            name=data["name"],
            type=data["type"],
            config=data.get("config", {}),
        )
        db.session.add(connector)
        db.session.commit()
        return jsonify({"message": "Connector created", "id": connector.id}), 201

    connectors = Connector.query.all()
    return jsonify([c.to_dict() for c in connectors])


@api_bp.route("/connectors/<int:id>", methods=["GET", "PUT", "DELETE"])
@login_required
def connector_detail(id: int):
    connector = Connector.query.get_or_404(id)

    if request.method == "DELETE":
        db.session.delete(connector)
        db.session.commit()
        return jsonify({"message": "Connector deleted"}), 200

    if request.method == "PUT":
        data = request.get_json()
        connector.name = data.get("name", connector.name)
        connector.type = data.get("type", connector.type)
        connector.config = data.get("config", connector.config)
        connector.status = data.get("status", connector.status)
        db.session.commit()
        return jsonify(connector.to_dict())

    return jsonify(connector.to_dict())
