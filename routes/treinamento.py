from flask import Blueprint, redirect, url_for
from flask_login import login_required, current_user
from views import treinamento as treinamento_views

treinamento_bp = Blueprint('treinamento', __name__, url_prefix="/treinamento")

treinamento_bp.add_url_rule("/", view_func=login_required(treinamento_views.listar_treinamentos), endpoint="listar", methods=["GET"])
treinamento_bp.add_url_rule("/novo", view_func=login_required(treinamento_views.novo), methods=["GET", "POST"], endpoint="novo")
treinamento_bp.add_url_rule("/criar", view_func=login_required(treinamento_views.criar_treinamento), endpoint="criar", methods=["GET", "POST"])
treinamento_bp.add_url_rule("/<int:id>", view_func=login_required(treinamento_views.detalhes_treinamento), endpoint="detalhes", methods=["GET"])
treinamento_bp.add_url_rule("/<int:id>/editar", view_func=login_required(treinamento_views.editar_treinamento), endpoint="editar", methods=["GET", "POST"])
treinamento_bp.add_url_rule("/<int:id>/deletar", view_func=login_required(treinamento_views.deletar_treinamento), endpoint="deletar", methods=["POST"])
treinamento_bp.add_url_rule("/<int:treinamento_id>/turmas", view_func=login_required(treinamento_views.listar_turmas), endpoint="listar_turmas", methods=["GET"])
treinamento_bp.add_url_rule("/<int:turma_id>/vincular", view_func=login_required(treinamento_views.vincular_alunos), endpoint="vincular", methods=["GET", "POST"])
