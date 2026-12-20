import sqlite3

# AVISO: Código exclusivo para estudo em ambiente de laboratório local.

def inicializar_banco(db_path: str = "lab.db") -> None:
    """Cria uma tabela de exemplo para testes locais."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def login_vulneravel(usuario: str, senha: str, db_path: str = "lab.db"):
    """Exemplo didático VULNERÁVEL a SQL Injection (não usar em produção)."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    query = f"SELECT id FROM usuarios WHERE usuario = '{usuario}' AND senha_hash = '{senha}'"
    resultado = cur.execute(query).fetchone()
    conn.close()
    return resultado


def login_seguro(usuario: str, senha_hash: str, db_path: str = "lab.db"):
    """Exemplo MITIGADO usando consulta parametrizada."""
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    query = "SELECT id FROM usuarios WHERE usuario = ? AND senha_hash = ?"
    resultado = cur.execute(query, (usuario, senha_hash)).fetchone()
    conn.close()
    return resultado
