# Exemplos SOLID

Cinco exemplos em Python, cada um violando um dos princípios SOLID,
para serem identificados e refatorados com auxílio de um agente de IA.

## Estrutura

- `1_single_responsibility/` — **S**ingle Responsibility Principle
- `2_open_closed/` — **O**pen/Closed Principle
- `3_liskov_substitution/` — **L**iskov Substitution Principle
- `4_interface_segregation/` — **I**nterface Segregation Principle
- `5_dependency_inversion/` — **D**ependency Inversion Principle

Cada pasta contém um `main.py` autocontido com a violação do princípio.

## Como rodar

```bash
cd 1_single_responsibility
python main.py
```

## Como usar com o agente

Pergunte algo como:

> "Esse código falha no princípio da Inversão de Dependência, me mostre
> exatamente onde."

O agente irá apontar a violação, propor a refatoração e aplicá-la em
uma branch separada. Veja `CLAUDE.md` para a estratégia de branches.
