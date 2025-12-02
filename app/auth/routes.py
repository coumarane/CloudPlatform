import datetime as dt

from flask import abort, jsonify, redirect, render_template, request, url_for, make_response, current_app
from flask_login import current_user, login_required, login_user, logout_user
import jwt

from app.models import User, db
from . import auth_bp


def _generate_tokens(user: User):
    secret = current_app.config.get("SECRET_KEY")
    access_minutes = current_app.config.get("ACCESS_TOKEN_EXPIRES_MIN", 15)
    refresh_days = current_app.config.get("REFRESH_TOKEN_EXPIRES_DAYS", 7)
    access_exp = dt.datetime.utcnow() + dt.timedelta(minutes=access_minutes)
    refresh_exp = dt.datetime.utcnow() + dt.timedelta(days=refresh_days)

    access_token = jwt.encode({"sub": user.id, "exp": access_exp}, secret, algorithm="HS256")
    refresh_token = jwt.encode({"sub": user.id, "exp": refresh_exp, "type": "refresh"}, secret, algorithm="HS256")
    user.refresh_token = refresh_token
    db.session.commit()
    return access_token, refresh_token


def _decode_token(token: str):
    secret = current_app.config.get("SECRET_KEY")
    try:
        return jwt.decode(token, secret, algorithms=["HS256"])
    except jwt.PyJWTError:
        return None


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        if current_user.is_authenticated:
            return redirect(url_for("web.index"))
        return render_template("auth/login.html")

    data = request.form or request.json or {}
    email = (data.get("email") or "").lower().strip()
    password = data.get("password")
    if not email or not password:
        return render_template("auth/login.html", error="Email and password are required"), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return render_template("auth/login.html", error="Invalid credentials"), 401

    login_user(user)
    access_token, refresh_token = _generate_tokens(user)

    resp = make_response(redirect(url_for("web.index")))
    resp.set_cookie("access_token", access_token, httponly=True, secure=False, samesite="Lax")
    resp.set_cookie("refresh_token", refresh_token, httponly=True, secure=False, samesite="Lax")
    return resp


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    resp = make_response(redirect(url_for("auth.login")))
    resp.delete_cookie("access_token")
    resp.delete_cookie("refresh_token")
    return resp


@auth_bp.route("/refresh", methods=["POST"])
def refresh():
    token = request.cookies.get("refresh_token") or (request.json or {}).get("refresh_token")
    if not token:
        abort(401, description="Missing refresh token")
    payload = _decode_token(token)
    if not payload or payload.get("type") != "refresh":
        abort(401, description="Invalid refresh token")

    user = User.query.get(payload.get("sub"))
    if not user or user.refresh_token != token:
        abort(401, description="Invalid refresh token")

    access_token, refresh_token = _generate_tokens(user)
    resp = jsonify({"access_token": access_token, "refresh_token": refresh_token})
    resp.set_cookie("access_token", access_token, httponly=True, secure=False, samesite="Lax")
    resp.set_cookie("refresh_token", refresh_token, httponly=True, secure=False, samesite="Lax")
    return resp
