from flask import Blueprint, jsonify, render_template, request

from models import Connector, Run, Workflow, db

main = Blueprint("main", __name__)


@main.route("/")
def index():
    from models import Environment

    total_connectors = Connector.query.count()
    aws_connectors = Connector.query.filter_by(type="AWS").count()
    azure_connectors = Connector.query.filter_by(type="Azure").count()
    total_runs = Run.query.count()
    recent_runs = (
        Run.query.order_by(Run.started_at.desc())
        .limit(5)
        .all()
    )
    environments = Environment.query.all()

    return render_template(
        "dashboard.html",
        total_connectors=total_connectors,
        aws_connectors=aws_connectors,
        azure_connectors=azure_connectors,
        total_runs=total_runs,
        recent_runs=recent_runs,
        environments=environments,
    )


@main.route("/connectors")
def connectors_page():
    connectors = Connector.query.all()
    return render_template("connectors.html", connectors=connectors)


@main.route("/api/connectors", methods=["GET", "POST"])
def api_connectors():
    if request.method == "POST":
        data = request.get_json()
        connector = Connector(
            name=data["name"],
            type=data["type"],
            config=data["config"],
        )
        db.session.add(connector)
        db.session.commit()
        return jsonify({"message": "Connector created", "id": connector.id}), 201

    connectors = Connector.query.all()
    return jsonify([
        {"id": c.id, "name": c.name, "type": c.type}
        for c in connectors
    ])


@main.route("/api/connectors/<int:id>", methods=["DELETE"])
def delete_connector(id: int):
    connector = Connector.query.get_or_404(id)
    db.session.delete(connector)
    db.session.commit()
    return jsonify({"message": "Connector deleted"}), 200


@main.route("/api/workflows", methods=["GET", "POST"])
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
    return jsonify([
        {"id": w.id, "name": w.name}
        for w in workflows
    ])
