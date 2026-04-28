"""
Exemplo 5 — Dependency Inversion Principle (DIP)

Módulos de alto nível não devem depender de módulos de baixo nível.
Ambos devem depender de abstrações. Além disso, abstrações não devem
depender de detalhes — detalhes devem depender de abstrações.

Aqui o `ServicoDeNotificacao` (alto nível: regra de negócio) instancia
DIRETAMENTE o `EnviadorDeEmail` (baixo nível: detalhe de implementação)
dentro do seu construtor. O serviço está amarrado, no código-fonte, a
uma forma específica de enviar mensagens.

Consequências:
  - Não dá para enviar SMS, push ou WhatsApp sem alterar o
    `ServicoDeNotificacao`.
  - Em testes, não dá para "trocar" o enviador por um falso/mock sem
    monkey-patch ou gambiarra.
  - O alto nível (regra de negócio) está dependendo do baixo nível
    (detalhe de transporte) — exatamente o contrário do que o DIP pede.
"""


class EnviadorDeEmail:
    def enviar(self, destinatario: str, mensagem: str) -> None:
        print(f"[EMAIL] Conectando ao SMTP...")
        print(f"[EMAIL] Para: {destinatario}")
        print(f"[EMAIL] Mensagem: {mensagem}")


class ServicoDeNotificacao:
    def __init__(self):
        self.enviador = EnviadorDeEmail()

    def notificar(self, destinatario: str, mensagem: str) -> None:
        self.enviador.enviar(destinatario, mensagem)


if __name__ == "__main__":
    servico = ServicoDeNotificacao()
    servico.notificar("ana@example.com", "Sua compra foi aprovada!")
