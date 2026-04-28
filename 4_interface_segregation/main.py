"""
Exemplo 4 — Interface Segregation Principle (ISP)

Clientes não devem ser forçados a depender de métodos que não usam.
Em outras palavras: prefira várias interfaces pequenas e específicas
em vez de uma interface "gorda" que obriga todo mundo a implementar
tudo.

Aqui temos uma "interface" `Trabalhador` (classe abstrata) que exige
três métodos: `trabalhar`, `comer` e `dormir`. Faz sentido para um
`Humano`. Mas um `Robo` também precisa trabalhar, e somos forçados
a implementar `comer` e `dormir` mesmo que não façam sentido nenhum
para ele. Resultado: métodos que levantam `NotImplementedError` ou
ficam vazios só para "satisfazer" a interface.

A interface está grande demais e está acoplando coisas que deveriam
estar separadas (capacidade de trabalhar vs. necessidades biológicas).
"""

from abc import ABC, abstractmethod


class Trabalhador(ABC):
    @abstractmethod
    def trabalhar(self) -> str: ...

    @abstractmethod
    def comer(self) -> str: ...

    @abstractmethod
    def dormir(self) -> str: ...


class Humano(Trabalhador):
    def trabalhar(self) -> str:
        return "Humano trabalhando 8 horas por dia"

    def comer(self) -> str:
        return "Humano almoçando ao meio-dia"

    def dormir(self) -> str:
        return "Humano dormindo 8 horas por noite"


class Robo(Trabalhador):
    def trabalhar(self) -> str:
        return "Robô trabalhando 24 horas por dia"

    def comer(self) -> str:
        raise NotImplementedError("Robôs não comem!")

    def dormir(self) -> str:
        raise NotImplementedError("Robôs não dormem!")


def gerenciar_jornada(trabalhador: Trabalhador) -> None:
    print(trabalhador.trabalhar())
    print(trabalhador.comer())
    print(trabalhador.dormir())


if __name__ == "__main__":
    print("--- Humano ---")
    gerenciar_jornada(Humano())
    print("\n--- Robô ---")
    gerenciar_jornada(Robo())
