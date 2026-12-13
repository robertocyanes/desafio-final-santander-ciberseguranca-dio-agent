"""Laboratório local de login com consulta SQL parametrizada.

Usa SQLite em memória, não inicia servidor e não armazena dados entre
execuções. A conta e a senha são fictícias e servem apenas para demonstração;
não use o exemplo nem credenciais em texto puro em um sistema de produção.
"""

import sqlite3


def criar_banco_em_memoria():
    """Cria uma base descartável com uma única conta fictícia de laboratório."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios ("
        "id INTEGER PRIMARY KEY, usuario TEXT NOT NULL, senha TEXT NOT NULL)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("aluno", "senha-laboratorio"),
    )
    conexao.commit()
    return conexao


def autenticar(conexao, usuario, senha):
    """Autentica usando parâmetros, sem incorporar entradas ao SQL."""
    consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    parametros = (usuario, senha)
    try:
        return conexao.execute(consulta, parametros).fetchone() is not None
    except sqlite3.Error:
        # A mensagem genérica evita expor detalhes internos da consulta.
        return False


def main():
    print("Laboratório local: login com consulta SQL parametrizada")
    print("Use apenas para estudo. Não use credenciais reais nem exponha este programa.\n")

    conexao = criar_banco_em_memoria()
    try:
        usuario = input("Usuário de laboratório: ")
        senha = input("Senha de laboratório: ")

        if autenticar(conexao, usuario, senha):
            print("Login demonstrativo realizado.")
        else:
            print("Falha no login.")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
