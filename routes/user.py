from flask import Blueprint
from views import users as users_views

users_bp = Blueprint('users', __name__, url_prefix="/users")

users_bp.add_url_rule("/",                          view_func=users_views.index),
users_bp.add_url_rule("/create",                    view_func=users_views.create, methods=["GET", "POST"]),
#users_bp.add_url_rule("/<int:user_id>/edit",        view_func=users_views.show),
#users_bp.add_url_rule("/<int:user ",                     view_func=users_views.index),
#users_bp.add_url_rule("/",                     view_func=users_views.index),













'''

@user_bp.route('/', methods=['GET'])
def test():
    return "Welcome to the User Page!"

@user_bp.route('/settings')
def settings():
    return "Welcome to the Settings Page!"

@user_bp.route('/dashboard')
def dashboard():
    name = session['email']
    return render_template('dashboard.html', name=name)

@user_bp.before_request
def check_authentication():
    if 'token' not in session:
        return redirect(url_for('auth.login'))

'''