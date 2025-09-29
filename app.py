from flask import Flask, render_template, redirect
from extensions import db, login_manager
from models.user import User
from routes.user import users_bp
from routes.auth import auth_bp


app = Flask(__name__)
app.config.from_object("config.Config")

db.init_app(app)
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
  return User.query.get(int(user_id))


app.register_blueprint(users_bp)
app.register_blueprint(auth_bp)


@app.route("/")
def home():
  return render_template("home.html")

if __name__ == "__main__":
  # The options break wsgi, I had to use `run()`
  app.run(debug=True)