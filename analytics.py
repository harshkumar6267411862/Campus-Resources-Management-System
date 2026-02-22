from flask import Blueprint

analytics_bp = Blueprint('analytics', __name__, url_prefix='/analytics')

@analytics_bp.route("/")
def analytics_dashboard():
    return "Analytics Dashboard"