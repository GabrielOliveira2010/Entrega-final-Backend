# Código: Gabriel Antônio de Oliveira
from flask import Blueprint, jsonify, request
from biblioteca.database import conectar_dados

autores_bp = Blueprint("autores", __name__)

# GET 
@autores_bp.route("/autores", methods=["GET"])
def listar_autores():
    conexao = conectar_dados()

    autores = conexao.execute(
        """
        SELECT * FROM autores
        ORDER BY id
        """
    ).fetchall()

    conexao.close()

    resultado = []

    for autor in autores:
        resultado.append({
            "id": autor["id"],
            "nome": autor["nome"],
            "nacionalidade": autor["nacionalidade"]
        })

    return jsonify(resultado)

# GET_id
@autores_bp.route("/autores/<int:id>", methods=["GET"])
def consultar_autor(id):
    conexao = conectar_dados()

    autor = conexao.execute(
        """
        SELECT * FROM autores
        WHERE id = ?
        """,
        (id,)
    ).fetchone()

    conexao.close()

    if autor is None:
        return jsonify({"erro": "Autor não encontrado"}), 404

    return jsonify({
        "id": autor["id"],
        "nome": autor["nome"],
        "nacionalidade": autor["nacionalidade"]
    }), 200

# POST
@autores_bp.route("/autores", methods=["POST"])
def cadastrar_autor():
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não informados"}), 400

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    if not nome or not nacionalidade:
        return jsonify({
            "erro": "Nome e nacionalidade são obrigatórios"
        }), 400

    conexao = conectar_dados()

    cursor = conexao.execute(
        """
        INSERT INTO autores (nome, nacionalidade)
        VALUES (?, ?)
        """,
        (nome, nacionalidade)
    )

    conexao.commit()

    novo_id = cursor.lastrowid

    conexao.close()

    return jsonify({
        "mensagem": "Autor cadastrado com sucesso",
        "id": novo_id,
        "nome": nome,
        "nacionalidade": nacionalidade
    }), 201

# PUT 
@autores_bp.route("/autores/<int:id>", methods=["PUT"])
def atualizar_autor(id):
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não informados"}), 400

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    if not nome or not nacionalidade:
        return jsonify({
            "erro": "Nome e nacionalidade são obrigatórios"
        }), 400

    conexao = conectar_dados()

    autor = conexao.execute(
        """
        SELECT * FROM autores
        WHERE id = ?
        """,
        (id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({"erro": "Autor não encontrado"}), 404

    conexao.execute(
        """
        UPDATE autores
        SET nome = ?, nacionalidade = ?
        WHERE id = ?
        """,
        (nome, nacionalidade, id)
    )

    conexao.commit()
    conexao.close()

    return jsonify({
        "mensagem": "Autor atualizado com sucesso",
        "id": id,
        "nome": nome,
        "nacionalidade": nacionalidade
    }), 200

# DELETE
@autores_bp.route("/autores/<int:id>", methods=["DELETE"])
def excluir_autor(id):
    conexao = conectar_dados()

    autor = conexao.execute(
        """
        SELECT * FROM autores
        WHERE id = ?
        """,
        (id,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({"erro": "Autor não encontrado"}), 404

    conexao.execute(
        """
        DELETE FROM autores
        WHERE id = ?
        """,
        (id,)
    )

    conexao.commit()
    conexao.close()

    return jsonify({
        "mensagem": "Autor excluído com sucesso"
    }), 200

