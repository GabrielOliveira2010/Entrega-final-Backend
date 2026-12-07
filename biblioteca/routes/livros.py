
# Código: Gabriel Antônio de Oliveira

from flask import Blueprint, jsonify, abort, request
from biblioteca.database import conectar_dados

livros_bp = Blueprint("livros", __name__)

# GET 
@livros_bp.route("/livros", methods=["GET"])
def listar_livros():
    conexao = conectar_dados()

    livros = conexao.execute(
        """
        SELECT
            livros.id,
            livros.titulo,
            livros.ano,
            autores.nome AS autor,
            autores.nacionalidade
        FROM livros
        JOIN autores
            ON livros.autorid = autores.id
        ORDER BY livros.id
        """
    ).fetchall()

    conexao.close()

    resultado = []

    for livro in livros:
        resultado.append({
            "id": livro["id"],
            "titulo": livro["titulo"],
            "ano": livro["ano"],
            "autor": livro["autor"],
            "nacionalidade": livro["nacionalidade"]
        })

    return jsonify(resultado)

# GET 
@livros_bp.route("/livros/<int:id>", methods=["GET"])
def buscar_livro(id):
    conexao = conectar_dados()

    livro = conexao.execute(
        """
        SELECT
            livros.id,
            livros.titulo,
            livros.ano,
            livros.autorid,
            autores.nome AS autor,
            autores.nacionalidade
        FROM livros
        JOIN autores
            ON livros.autorid = autores.id
        WHERE livros.id = ?
        """,
        (id,)
    ).fetchone()

    conexao.close()

    if livro is None:
        abort(404)

    return jsonify({
        "id": livro["id"],
        "titulo": livro["titulo"],
        "ano": livro["ano"],
        "autorid": livro["autorid"],
        "autor": livro["autor"],
        "nacionalidade": livro["nacionalidade"]
    }), 200

# POST - Cadastrar novo livro
@livros_bp.route("/livros", methods=["POST"])
def cadastrar_livro():
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não informados"}), 400

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autorid = dados.get("autorid")

    if not titulo or ano is None or autorid is None:
        return jsonify({
            "erro": "Titulo, ano e autorid são obrigatórios"
        }), 400

    conexao = conectar_dados()

    autor = conexao.execute(
        "SELECT id FROM autores WHERE id = ?",
        (autorid,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({"erro": "Autor não encontrado"}), 404

    cursor = conexao.execute(
        """
        INSERT INTO livros (titulo, ano, autorid)
        VALUES (?, ?, ?)
        """,
        (titulo, ano, autorid)
    )

    conexao.commit()

    novo_id = cursor.lastrowid

    conexao.close()

    return jsonify({
        "mensagem": "Livro cadastrado com sucesso",
        "id": novo_id,
        "titulo": titulo,
        "ano": ano,
        "autorid": autorid
    }), 201

# PUT
@livros_bp.route("/livros/<int:id>", methods=["PUT"])
def atualizar_livro(id):
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Dados não informados"}), 400

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autorid = dados.get("autorid")

    if not titulo or ano is None or autorid is None:
        return jsonify({
            "erro": "Titulo, ano e autorid são obrigatórios"
        }), 400

    conexao = conectar_dados()

    livro = conexao.execute(
        "SELECT id FROM livros WHERE id = ?",
        (id,)
    ).fetchone()

    if livro is None:
        conexao.close()
        return jsonify({"erro": "Livro não encontrado"}), 404

    autor = conexao.execute(
        "SELECT id FROM autores WHERE id = ?",
        (autorid,)
    ).fetchone()

    if autor is None:
        conexao.close()
        return jsonify({"erro": "Autor não encontrado"}), 404

    conexao.execute(
        """
        UPDATE livros
        SET titulo = ?, ano = ?, autorid = ?
        WHERE id = ?
        """,
        (titulo, ano, autorid, id)
    )

    conexao.commit()
    conexao.close()

    return jsonify({
        "mensagem": "Livro atualizado com sucesso",
        "id": id,
        "titulo": titulo,
        "ano": ano,
        "autorid": autorid
    }), 200

# DELETE 
@livros_bp.route("/livros/<int:id>", methods=["DELETE"])
def excluir_livro(id):
    conexao = conectar_dados()

    livro = conexao.execute(
        "SELECT id FROM livros WHERE id = ?",
        (id,)
    ).fetchone()

    if livro is None:
        conexao.close()
        abort(404)

    conexao.execute(
        "DELETE FROM livros WHERE id = ?",
        (id,)
    )

    conexao.commit()
    conexao.close()

    return jsonify({
        "mensagem": "Livro excluído com sucesso"
    }), 200
