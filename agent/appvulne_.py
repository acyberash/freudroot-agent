import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect['banco_de_dados.db']
    cursor = conexao.cursor()

#O problema não é o banco de dados, mas sim em em misturar comando SQL com Dados fornecidos pelo usuário. 
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    
    if resultado:
        return "Acesso Concedido!"
    else:
        return "Acesso Negado!"

#Prompt1: Atue como um especialista em Cibersegurança e AppSec. 
# Leia o arquivo app.py na pasta agent. Identifique se existe alguma vulnerabilidade crítica e explique como um atacante poderia explorá-la. 
# Cite todas as técnicas e ferramentas correspondente no MITRE ATT&CK e reescreva o código como um defensor, corrigindo a falha de forma segura e eficaz.
