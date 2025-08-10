from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

users_bp = Blueprint('users', __name__)

# Decorator helper to require role
def role_required(required_role):
    def wrapper(fn):
        @jwt_required()
        def decorator(*args, **kwargs):
            claims = get_jwt()
            role = claims.get("role")
            if role != required_role:
                return jsonify({"error": "Forbidden - insufficient role"}), 403
            return fn(*args, **kwargs)
        # preserve function name for Flask
        decorator.__name__ = fn.__name__
        return decorator
    return wrapper

@users_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    identity = get_jwt_identity()  # this is user id as string
    claims = get_jwt()
    role = claims.get("role")
    return jsonify({"user_id": identity, "role": role}), 200

# example admin-only endpoint
@users_bp.route("/admin-area", methods=["GET"])
@role_required("admin")
def admin_area():
    return jsonify({"message": "Welcome admin"}), 200