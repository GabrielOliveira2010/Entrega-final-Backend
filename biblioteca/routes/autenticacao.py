
# Código: Gabriel Antônio de Oliveira

from flask import Blueprint, request, jsonify
from biblioteca.database import conectar_dados
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

autenticacao_bp = Blueprint("auth", __name__)

# POST - Cadastrar usuário
@autenticacao_bp.route("/cadastro", methods=["POST"])
def cadastrousuario():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "Aviso": "Coloque no formato correto"
        }), 400

    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")

    if not nome or not email or not senha:
        return jsonify({
            "Aviso": "Todos os campos obrigatorios"
        }), 400

    senha = generate_password_hash(senha)

    conexao = conectar_dados()

    conexao.execute("""
        INSERT INTO usuarios(nome, email, senha)
        VALUES (?, ?, ?)
    """, (nome, email, senha))

    conexao.commit()
    conexao.close()

    return jsonify({
        "Aviso": "Usuario cadastrado com sucesso"
    }), 201

# POST - Realizar login
@autenticacao_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "Aviso": "Coloque no formato correto"
        }), 400

    email = dados.get("email")
    senha = dados.get("senha")

    if not email or not senha:
        return jsonify({
            "Aviso": "Email e senha obrigatorios"
        }), 400

    conexao = conectar_dados()

    usuario = conexao.execute(
        """
        SELECT * FROM usuarios
        WHERE email = ?
        """,
        (email,)
    ).fetchone()

    conexao.close()

    if usuario is None or not check_password_hash(usuario["senha"], senha):
        return jsonify({
            "Aviso": "Email ou senha incorretos"
        }), 401

    token = create_access_token(
        identity=str(usuario["id"])
    )

    return jsonify({
        "Aviso": "Login realizado com sucesso",
        "token": token
    }), 200

# GET - Consultar perfil autenticado
@autenticacao_bp.route("/perfil", methods=["GET"])
@jwt_required()
def perfil():

    id_usuario = get_jwt_identity()

    conexao = conectar_dados()

    usuario = conexao.execute(
        """
        SELECT id, nome, email
        FROM usuarios
        WHERE id = ?
        """,
        (id_usuario,)
    ).fetchone()

    conexao.close()

    if usuario is None:
        return jsonify({
            "Aviso": "Usuario nao encontrado"
        }), 404

    return jsonify({
        "id": usuario["id"],
        "nome": usuario["nome"],
        "email": usuario["email"]
    }), 200
