#Codigo Gabriel Antônio de Oliveira
import sqlite3

conexao = sqlite3.connect("biblioteca.db")
conexao.execute("PRAGMA foreign_keys = ON")

try:
    cursor = conexao.cursor()

    # Criando a tabela autores
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS autores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            nacionalidade TEXT
        )
    """)

    # Criando a tabela livros
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            ano INTEGER,
            autorid INTEGER NOT NULL,
            FOREIGN KEY (autorid) REFERENCES autores(id)
        )
    """)

    # Lista de autores
    autores = [
        ("Jose Saramgo", "Brasileiro"),
        ("J.K", "Britânica"),
        ("Tolkien", "Britânico"),
        ("Tolstoi", "Russo"),
        ("Kafka", "Tcheco")
    ]

    # Inserindo autores sem duplicar
    for nome, nacionalidade in autores:
        cursor.execute("""
            SELECT id FROM autores
            WHERE nome = ? AND nacionalidade = ?
        """, (nome, nacionalidade))

        if cursor.fetchone() is None:
            cursor.execute("""
                INSERT INTO autores (nome, nacionalidade)
                VALUES (?, ?)
            """, (nome, nacionalidade))

    # Lista de livros
    livros = [
        ("ABC das letras", 2000, "Jose Saramgo"),
        ("Harry Potter", 2000, "J.K"),
        ("Percy Jackson", 2000, "Tolkien"),
        ("A morte de Ivan Ilitch", 2000, "Tolstoi"),
        ("Metamorfose", 2000, "Kafka")
    ]

    # Inserindo livros e relacionando com seus autores
    for titulo, ano, nome_autor in livros:

        cursor.execute("""
            SELECT id FROM autores
            WHERE nome = ?
        """, (nome_autor,))

        autor = cursor.fetchone()

        if autor is None:
            raise ValueError(f"Autor não encontrado: {nome_autor}")

        autor_id = autor[0]

        cursor.execute("""
            SELECT id FROM livros
            WHERE titulo = ? AND ano = ? AND autorid = ?
        """, (titulo, ano, autor_id))

        if cursor.fetchone() is None:
            cursor.execute("""
                INSERT INTO livros (titulo, ano, autorid)
                VALUES (?, ?, ?)
            """, (titulo, ano, autor_id))

    # Salvando as alterações
    conexao.commit()

    print("Banco de dados salvo com sucesso!")

    cursor.execute("SELECT COUNT(*) FROM autores")
    print(f"Autores cadastrados: {cursor.fetchone()[0]}")

    cursor.execute("SELECT COUNT(*) FROM livros")
    print(f"Livros cadastrados: {cursor.fetchone()[0]}")

except Exception as erro:
    conexao.rollback()
    print("Erro ao executar o banco de dados:", erro)

finally:
    conexao.close()
