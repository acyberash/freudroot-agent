import sqlite3
import tempfile
import unittest
from pathlib import Path

from agent.app import fazer_login, gerar_hash_senha


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = Path(self.temp_dir.name) / "usuarios.db"
        with sqlite3.connect(self.database) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios ("
                "username TEXT PRIMARY KEY, password_hash TEXT NOT NULL)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                ("estudante", gerar_hash_senha("senha-correta")),
            )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_login_aceita_senha_correta(self):
        self.assertEqual(
            fazer_login("estudante", "senha-correta", self.database),
            "Acesso Concedido!",
        )

    def test_login_rejeita_senha_incorreta(self):
        self.assertEqual(
            fazer_login("estudante", "senha-errada", self.database),
            "Acesso Negado!",
        )

    def test_login_nao_trata_entrada_como_sql(self):
        self.assertEqual(
            fazer_login("' OR '1'='1", "qualquer-senha", self.database),
            "Acesso Negado!",
        )

    def test_hash_de_senha_usa_salt_aleatorio(self):
        primeiro = gerar_hash_senha("senha-correta")
        segundo = gerar_hash_senha("senha-correta")
        self.assertNotEqual(primeiro, segundo)


if __name__ == "__main__":
    unittest.main()
