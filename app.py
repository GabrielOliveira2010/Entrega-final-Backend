#Codigo Gabriel Antônio de Oliveira
from flask import Flask, jsonify, make_response 
from flask_jwt_extended import JWTManager

from biblioteca.database import tabela
from biblioteca.routes.autores import autores_bp
from biblioteca.routes.livros import livros_bp
from biblioteca.routes.autenticacao import autenticacao_bp

app = Flask(__name__)

# Configuração do JWT
app.config["JWT_SECRET_KEY"] = "minha-chave-secreta"

# Criando as tabelas no banco
tabela()

# Inicializando o JWT
jwt = JWTManager(app)

# Registrando as rotas
app.register_blueprint(autores_bp)
app.register_blueprint(livros_bp)
app.register_blueprint(autenticacao_bp)

# Rota inicial
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "AVISO": "API de Biblioteca",
        "rotas": ["/autores", "/livros"]
    }), 200

# Tratamento de erro 404
@app.errorhandler(404)
def erro(erro):
    return jsonify({
        "erro": True,
        "Aviso": "Rota não encontrada",
        "status": 404
    })

@app.route("/status", methods=["GET"])
def verificacao():
    resposta = make_response(
        jsonify({
            "AVISO":"API em estabilidade",
            "nivel":"online"
        }),200
    )

    resposta.headers["API-Biblioteca"] = "Versao 4.0"
    return resposta

if __name__ == "__main__":
    app.run(debug=True)
