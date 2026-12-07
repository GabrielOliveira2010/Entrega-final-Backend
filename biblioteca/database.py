import sqlite3

def conectar_dados():
    conexao= sqlite3.connect("biblioteca.db")
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao

def tabela():
    conexao = conectar_dados()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXIST usuarios(
    id INTERGER PRIMARY KEY AUTOICREMENT,
    nome TEXT NOT NULL
    email TEXT NOT NULL UNIQUE,
    SENHA TEXT NOT NULL,
    perfil TETX NOT NULL DEFAULT "usuarios",)
""")

    conexao.commit()
    conexao.close()

print("Tabelas criadas")