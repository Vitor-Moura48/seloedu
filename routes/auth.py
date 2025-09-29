from flask import Blueprint, render_template, abort, session, redirect, request, url_for
from views import auth as auth_views

auth_bp = Blueprint('auth', __name__, url_prefix="/auth")

auth_bp.add_url_rule("/login", view_func=auth_views.login, methods=["GET", "POST"])
auth_bp.add_url_rule("/logout", view_func=auth_views.logout)
