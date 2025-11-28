from flask import render_template, redirect, url_for, request, flash, abort, jsonify
from flask_login import login_required, current_user
from models.treinamento import Treinamento
from models.turma_model import Turma
from models.user import User
from extensions import db
from datetime import datetime, date

# Funções auxiliares (se necessário)
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif'}

@login_required
def listar_treinamentos():
    treinamentos = Treinamento.query.all()
    return render_template("treinamento/listar.html", treinamentos=treinamentos)

@login_required
def novo():
    if current_user.role != 'coordenador':
        abort(403)

    if request.method == "POST":
        nome = request.form.get("nome")
        descricao = request.form.get("descricao")
        data_inicio_str = request.form.get("data_inicio")
        data_fim_str = request.form.get("data_fim")

        if not nome or not data_inicio_str:
            flash("Nome e Data de Início são obrigatórios!", "danger")
            return render_template("treinamento/novo.html", form_data=request.form)

        try:
            data_inicio = datetime.fromisoformat(data_inicio_str)
            data_fim = datetime.fromisoformat(data_fim_str) if data_fim_str else None
        except ValueError:
            flash("Formato de data inválido. Use YYYY-MM-DDTHH:MM.", "danger")
            return render_template("treinamento/novo.html", form_data=request.form)

        treinamento = Treinamento(
            nome=nome,
            descricao=descricao,
            data_inicio=data_inicio,
            data_fim=data_fim,
            coordenador_id=current_user.id
        )
        db.session.add(treinamento)
        db.session.commit()

        flash("Treinamento criado com sucesso!", "success")
        return redirect(url_for("treinamento.listar"))

    return render_template("treinamento/novo.html")

@login_required
def criar_treinamento():
    # Esta função é um alias para 'novo' e pode ser removida se 'novo' for suficiente.
    # Ou, pode-se criar um formulário mais robusto aqui.
    return novo()

@login_required
def detalhes_treinamento(id):
    treinamento = Treinamento.query.get_or_404(id)
    return render_template("treinamento/detalhes.html", treinamento=treinamento)

@login_required
def editar_treinamento(id):
    treinamento = Treinamento.query.get_or_404(id)
    if current_user.role != 'coordenador' or treinamento.coordenador_id != current_user.id:
        abort(403)

    if request.method == "POST":
        treinamento.nome = request.form.get("nome")
        treinamento.descricao = request.form.get("descricao")
        data_inicio_str = request.form.get("data_inicio")
        data_fim_str = request.form.get("data_fim")

        if not treinamento.nome or not data_inicio_str:
            flash("Nome e Data de Início são obrigatórios!", "danger")
            return render_template("treinamento/editar.html", treinamento=treinamento)

        try:
            treinamento.data_inicio = datetime.fromisoformat(data_inicio_str)
            treinamento.data_fim = datetime.fromisoformat(data_fim_str) if data_fim_str else None
        except ValueError:
            flash("Formato de data inválido. Use YYYY-MM-DDTHH:MM.", "danger")
            return render_template("treinamento/editar.html", treinamento=treinamento)
        
        db.session.commit()
        flash("Treinamento atualizado com sucesso!", "success")
        return redirect(url_for("treinamento.detalhes", id=treinamento.id))

    return render_template("treinamento/editar.html", treinamento=treinamento)

@login_required
def deletar_treinamento(id):
    treinamento = Treinamento.query.get_or_404(id)
    if current_user.role != 'coordenador' or treinamento.coordenador_id != current_user.id:
        abort(403)
    
    if request.method == "POST":
        db.session.delete(treinamento)
        db.session.commit()
        flash("Treinamento deletado com sucesso!", "success")
        return redirect(url_for("treinamento.listar"))
    
    return redirect(url_for("treinamento.detalhes", id=treinamento.id)) # Or render a confirmation page

@login_required
def listar_turmas(treinamento_id):
    treinamento = Treinamento.query.get_or_404(treinamento_id)
    turmas = treinamento.turmas.all()  # Accessing turmas through the back-reference
    return render_template("treinamento/listar_turmas.html", treinamento=treinamento, turmas=turmas)

@login_required
def vincular_alunos(turma_id):
    turma = Turma.query.get_or_404(turma_id)

    if current_user.role != 'coordenador': # Only coordinator can link students
        abort(403)
    
    # Get all users with 'aluno' role who are not already in this turma
    alunos_disponiveis = User.query.filter_by(role='aluno').except_(turma.alunos).all()

    if request.method == "POST":
        aluno_ids = request.form.getlist("alunos_selecionados")
        for aluno_id in aluno_ids:
            aluno = User.query.get(aluno_id)
            if aluno and aluno not in turma.alunos:
                turma.alunos.append(aluno)
        db.session.commit()
        flash("Alunos vinculados com sucesso!", "success")
        return redirect(url_for("treinamento.listar_turmas", treinamento_id=turma.treinamento_id))

    return render_template("treinamento/vincular_alunos.html", turma=turma, alunos_disponiveis=alunos_disponiveis)