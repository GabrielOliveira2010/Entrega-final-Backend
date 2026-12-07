
from flask import Blueprint, jsonify, request
from biblioteca.database import conectar_dados

autores_bp = Blueprint("autores", __name__)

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
