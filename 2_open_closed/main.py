"""
Exemplo 2 — Open/Closed Principle (OCP)

Classes devem estar ABERTAS para extensão, mas FECHADAS para modificação.

Aqui a classe `CalculadoraDeArea` decide o que fazer com base em um
`if/elif/elif` no atributo `tipo`. Toda vez que aparecer uma nova forma
geométrica (trapézio, losango, hexágono...) precisamos EDITAR esse
método — ou seja, modificar a classe que já funciona, correndo o risco
de quebrar o que já estava certo.

A classe está aberta para modificação (precisa ser alterada para
crescer) e fechada para extensão (não dá para adicionar uma forma nova
sem mexer no código existente). Exatamente o oposto do que o OCP pede.
"""


class CalculadoraDeArea:
    def calcular(self, forma: dict) -> float:
        if forma["tipo"] == "retangulo":
            return forma["largura"] * forma["altura"]
        elif forma["tipo"] == "circulo":
            return 3.14159 * forma["raio"] ** 2
        elif forma["tipo"] == "triangulo":
            return (forma["base"] * forma["altura"]) / 2
        else:
            raise ValueError(f"Forma desconhecida: {forma['tipo']}")


if __name__ == "__main__":
    calc = CalculadoraDeArea()

    formas = [
        {"tipo": "retangulo", "largura": 10, "altura": 5},
        {"tipo": "circulo", "raio": 7},
        {"tipo": "triangulo", "base": 6, "altura": 4},
    ]

    for forma in formas:
        area = calc.calcular(forma)
        print(f"Área do {forma['tipo']}: {area:.2f}")
