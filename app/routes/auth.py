from flask import Blueprint, request, jsonify, current_app
from .. import db, bcrypt
from ..models import User
from flask_jwt_extended import create_access_token
from config import Config

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    email = data.get("email")
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "user")  # optional

    if not email or not password or not username:
        return jsonify({"error": "email, username and password required"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already exists"}), 400

    user = User(username=username, email=email, role=role)
    user.set_password(password, bcrypt)
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password, bcrypt):
        return jsonify({"error": "Invalid credentials"}), 401

    # IMPORTANT: identity must be string. Put role in additional_claims
    additional_claims = {"role": user.role}
    token = create_access_token(identity=str(user.id), additional_claims=additional_claims)

    return jsonify({"access_token": token}), 200