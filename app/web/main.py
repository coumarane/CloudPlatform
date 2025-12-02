from flask import Blueprint, render_template, request
from flask_login import login_required
from sqlalchemy import and_, func

from app.models import (
    Connector,
    Environment,
    EnvironmentVariable,
    Run,
    Secret,
    Workflow,
    db,
)

web_bp = Blueprint("web", __name__)


@web_bp.route("/")
@login_required
def index():
    total_connectors = Connector.query.count()
    aws_connectors = Connector.query.filter_by(type="AWS").count()
    azure_connectors = Connector.query.filter_by(type="Azure").count()
    total_runs = Run.query.count()
    recent_runs = Run.query.order_by(Run.started_at.desc()).limit(5).all()
    environments = Environment.query.all()

    return render_template(
        "dashboard.html",
        active_page="dashboard",
        total_connectors=total_connectors,
        aws_connectors=aws_connectors,
        azure_connectors=azure_connectors,
        total_runs=total_runs,
        recent_runs=recent_runs,
        environments=environments,
    )


@web_bp.route("/connectors")
@login_required
def connectors():
    connectors = Connector.query.all()
    return render_template("connectors.html", active_page="connectors", connectors=connectors)


@web_bp.route("/environments")
@login_required
def environments():
    environments = Environment.query.order_by(Environment.name).all()
    tab = request.args.get("tab", "history")
    selected_env_id = request.args.get("env", type=int)
    selected_env = next((env for env in environments if env.id == selected_env_id), None)

    if not selected_env and environments:
        selected_env = environments[0]

    run_counts = dict(
        db.session.query(Run.environment, func.count(Run.id))
        .group_by(Run.environment)
        .all()
    )

    deployment_history = []
    if selected_env:
        deployment_history = (
            Run.query.filter_by(environment=selected_env.name)
            .order_by(Run.started_at.desc())
            .limit(10)
            .all()
        )

    environment_variables = []
    secrets = []

    if selected_env:
        environment_variables = (
            EnvironmentVariable.query.filter_by(environment_id=selected_env.id)
            .order_by(EnvironmentVariable.key.asc())
            .all()
        )

        secrets = (
            Secret.query.filter_by(environment_id=selected_env.id)
            .order_by(Secret.updated_at.desc())
            .all()
        )

        latest_runs_subq = (
            db.session.query(
                Run.workflow_id, func.max(Run.started_at).label("max_started")
            )
            .filter(Run.environment == selected_env.name)
            .group_by(Run.workflow_id)
            .subquery()
        )

        connected_workflows = (
            db.session.query(Workflow, Run)
            .join(latest_runs_subq, Workflow.id == latest_runs_subq.c.workflow_id)
            .join(
                Run,
                and_(
                    Run.workflow_id == Workflow.id,
                    Run.started_at == latest_runs_subq.c.max_started,
                ),
            )
            .order_by(Run.started_at.desc())
            .all()
        )
    else:
        connected_workflows = []

    return render_template(
        "environments.html",
        active_page="environments",
        environments=environments,
        selected_env=selected_env,
        deployment_history=deployment_history,
        run_counts=run_counts,
        tab=tab,
        environment_variables=environment_variables,
        secrets=secrets,
        connected_workflows=connected_workflows,
    )
