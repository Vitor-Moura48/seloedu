from flask import render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from models.user import User
from extensions import db

@login_required
def index():
    usuarios = User.query.all()
    return render_template("users/index.html", usuarios=usuarios)

@login_required
def create():
    if request.method == "POST":
        nome  = request.form.get("nome")
        email = request.form.get("email")
        role  = request.form.get("role", "aluno")
        senha = request.form.get("password")

        if current_user.role == "coordenador" and role == "coordenador":
            flash("Coordenador não pode criar outro coordenador.", "warning")

            return render_template("users/form.html", form_data={"nome": nome, "email": email, "role": "aluno"})
    
        if not senha:
            flash("A senha é obrigatória", "danger")
            return render_template("users/form.html", form_data={"nome": nome, "email": email, "role": "aluno"})
        
        user = user(nome=nome, email=email, role=role)
        user.set_password(senha)
        db.session.add(user)
        db.session.commit()

        flash("Usuário criado com sucesso!", "sucess")
        return redirect(url_for("users.index"))
    
    return render_template("users/form.html")