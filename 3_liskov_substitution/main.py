"""
Exemplo 3 — Liskov Substitution Principle (LSP)

Subclasses devem poder substituir suas classes-base sem quebrar o
comportamento esperado pelo cliente.

Aqui temos `Ave` com o método `voar()`. `Pardal` herda e voa
normalmente. Mas `Pinguim` também herda de `Ave` — e pinguins
não voam. Para "resolver", o método `voar()` do pinguim levanta
uma exceção.

A função `fazer_ave_voar(ave: Ave)` espera receber qualquer `Ave`
e chamá-la para voar. Quando passamos um `Pinguim`, o programa
explode em runtime — ou seja, o `Pinguim` NÃO é substituível por
uma `Ave` no contexto em que `Ave` é usada. Isso viola o LSP:
a hierarquia de classes está modelada de um jeito que mente sobre
o comportamento real dos objetos.
"""


class Ave:
    def __init__(self, nome: str):
        self.nome = nome

    def voar(self) -> str:
        return f"{self.nome} está voando alto!"


class Pardal(Ave):
    pass


class Pinguim(Ave):
    def voar(self) -> str:
        raise Exception(f"{self.nome} é um pinguim — pinguins não voam!")


def fazer_ave_voar(ave: Ave) -> None:
    print(ave.voar())


if __name__ == "__main__":
    aves = [
        Pardal("Pardalzinho"),
        Pinguim("Pingu"),
    ]

    for ave in aves:
        fazer_ave_voar(ave)
