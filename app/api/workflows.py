from flask import Blueprint, jsonify, request
from flask_login import login_required

from app.models import Step, Workflow, db

api_bp = Blueprint("api_workflows", __name__, url_prefix="/api")


@api_bp.route("/workflows", methods=["GET", "POST"])
@login_required
def workflows():
    if request.method == "POST":
        data = request.get_json()
        workflow = Workflow(
            name=data["name"],
            description=data.get("description"),
        )
        db.session.add(workflow)
        db.session.commit()
        return jsonify({"message": "Workflow created", "id": workflow.id}), 201

    workflows = Workflow.query.all()
    return jsonify([w.to_dict() for w in workflows])


@api_bp.route("/workflows/<int:id>", methods=["GET", "PUT", "DELETE"])
@login_required
def workflow_detail(id: int):
    workflow = Workflow.query.get_or_404(id)

    if request.method == "DELETE":
        db.session.delete(workflow)
        db.session.commit()
        return jsonify({"message": "Workflow deleted"}), 200

    if request.method == "PUT":
        data = request.get_json()
        workflow.name = data.get("name", workflow.name)
        workflow.description = data.get("description", workflow.description)
        db.session.commit()
        return jsonify(workflow.to_dict())

    return jsonify(workflow.to_dict())
