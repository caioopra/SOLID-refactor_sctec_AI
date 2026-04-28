"""
Exemplo 1 — Single Responsibility Principle (SRP)

Uma classe deve ter apenas UM motivo para mudar.

Aqui a classe `Usuario` tem três responsabilidades misturadas:
  1. Representar os dados do usuário.
  2. Persistir o usuário no banco de dados.
  3. Enviar email de boas-vindas.
  4. Gerar um relatório textual.

Se o formato do banco mudar, ou o serviço de email mudar, ou o template
do relatório mudar, a mesma classe precisa ser alterada — três motivos
diferentes para mexer no mesmo arquivo.
"""


class Usuario:
    def __init__(self, nome: str, email: str):
        self.nome = nome
        self.email = email

    def salvar_no_banco(self) -> None:
        print("Conectando ao banco de dados...")
        print(
            f"INSERT INTO usuarios (nome, email) "
            f"VALUES ('{self.nome}', '{self.email}')"
        )

    def enviar_email_boas_vindas(self) -> None:
        print("Conectando ao servidor SMTP...")
        print(f"Para: {self.email}")
        print(f"Assunto: Bem-vindo(a), {self.nome}!")
        print("Corpo: Obrigado por se cadastrar em nosso sistema.")

    def gerar_relatorio(self) -> str:
        return (
            "===== RELATÓRIO DE USUÁRIO =====\n"
            f"Nome:  {self.nome}\n"
            f"Email: {self.email}\n"
            "================================"
        )


if __name__ == "__main__":
    usuario = Usuario("Ana Silva", "ana@example.com")
    usuario.salvar_no_banco()
    print()
    usuario.enviar_email_boas_vindas()
    print()
    print(usuario.gerar_relatorio())
