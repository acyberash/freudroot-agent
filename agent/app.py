import hashlib
import hmac
import secrets
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("banco_de_dados.db")
_ITERACOES_PBKDF2 = 600_000
_ITERACOES_MINIMAS = 600_000
_ITERACOES_MAXIMAS = 1_000_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = 32


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 com salt aleatório para cadastro de usuários."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    salt = secrets.token_bytes(_TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${_ITERACOES_PBKDF2}${salt.hex()}${derivado.hex()}"


def _verificar_senha(senha, hash_armazenado):
    try:
        algoritmo, iteracoes_texto, salt_hex, hash_hex = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except (AttributeError, TypeError, ValueError):
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or not _ITERACOES_MINIMAS <= iteracoes <= _ITERACOES_MAXIMAS
        or len(salt) != _TAMANHO_SALT
        or len(hash_esperado) != _TAMANHO_HASH
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario, senha, caminho_banco=DB_PATH):
    """Valida credenciais sem interpolar dados na consulta SQL.

    A tabela esperada é usuarios(username TEXT, password_hash TEXT), e
    password_hash deve ser produzido por gerar_hash_senha().
    """
    if (
        not isinstance(usuario, str)
        or not usuario
        or not isinstance(senha, str)
        or not senha
    ):
        return "Acesso Negado!"

    conexao = sqlite3.connect(caminho_banco, timeout=5)
    try:
        cursor = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and _verificar_senha(senha, resultado[0]):
        return "Acesso Concedido!"
    return "Acesso Negado!"
