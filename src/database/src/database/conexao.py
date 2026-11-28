import os
import sqlite3


class ConexaoDB:
    def __init__(self, nome_banco: str = "cantina_facil.db"):
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        self.caminho_banco = os.path.join(pasta_atual, nome_banco)
        self.caminho_schema = os.path.join(pasta_atual, "schema.sql")

    def conectar(self):
        try:
            conn = sqlite3.connect(self.caminho_banco)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as erro:
            print(f" Erro ao conectar ao banco de dados: {erro}")
            return None

    def inicializar_banco(self):
        conn = self.conectar()
        if conn is None:
            return

        try:
            with open(self.caminho_schema, "r", encoding="utf-8") as arquivo:
                script_sql = arquivo.read()
            cursor = conn.cursor()
            cursor.executescript(script_sql)
            conn.commit()
        except (sqlite3.Error, FileNotFoundError) as erro:
            print(f" Erro ao inicializar tabelas do banco: {erro}")
        finally:
            conn.close()
