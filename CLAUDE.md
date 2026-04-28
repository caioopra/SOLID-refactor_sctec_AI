# Exemplos SOLID — guia para o agente

Este repositório contém **5 exemplos didáticos** em Python, cada um violando
intencionalmente um dos princípios SOLID. O objetivo é que um agente de IA
identifique a violação, mostre exatamente onde ela está, proponha a refatoração
e aplique as alterações criando os arquivos necessários.

## Estrutura

```
exemplo_solid/
├── 1_single_responsibility/   # S — Single Responsibility Principle
├── 2_open_closed/             # O — Open/Closed Principle
├── 3_liskov_substitution/     # L — Liskov Substitution Principle
├── 4_interface_segregation/   # I — Interface Segregation Principle
└── 5_dependency_inversion/    # D — Dependency Inversion Principle
```

Cada pasta contém um `main.py` autocontido. Rode com `python main.py` dentro
da pasta para ver o comportamento atual (com a falha).

## Estratégia de branches (OBRIGATÓRIA)

Toda correção sugerida pelo agente **deve** ser feita em uma branch separada,
nunca diretamente em `main`. O fluxo é:

1. **`main`** — contém os 5 exemplos *com* as violações. Nada é corrigido aqui.
2. **Uma branch por correção**, partindo sempre de `main`:
   - `fix/srp` — correção do exemplo 1 (Single Responsibility)
   - `fix/ocp` — correção do exemplo 2 (Open/Closed)
   - `fix/lsp` — correção do exemplo 3 (Liskov Substitution)
   - `fix/isp` — correção do exemplo 4 (Interface Segregation)
   - `fix/dip` — correção do exemplo 5 (Dependency Inversion)
3. **`fix/all`** — branch final que integra todas as 5 correções (merge das
   branches acima ou rebase sequencial).

### Regras para o agente

- Antes de aplicar qualquer alteração de código, **verifique a branch atual**
  com `git branch --show-current`.
- Se estiver em `main`, **crie e troque para a branch específica do princípio**
  antes de editar (`git checkout -b fix/<sigla>`).
- **Nunca** misture correções de princípios diferentes na mesma branch
  (exceto em `fix/all`).
- Cada branch de correção deve modificar **apenas** os arquivos da pasta
  correspondente ao princípio que está sendo corrigido.
- Ao finalizar uma correção, faça um commit com mensagem no formato:
  `fix(<sigla>): <descrição curta>` (ex.: `fix(srp): separa persistência e envio de email`).
- A branch `fix/all` só deve ser construída depois que todas as 5 branches
  individuais existirem.

### Inicialização (se ainda não houver repositório git)

```bash
git init
git add .
git commit -m "chore: exemplos SOLID com violações intencionais"
```

A partir daí, `main` (ou `master`) já conterá as falhas, e cada correção
seguirá o fluxo descrito acima.

## Fluxo de interação esperado

O usuário fará perguntas como:

> "Esse código falha no princípio da Inversão de Dependência, me mostre
> exatamente onde."

O agente deve:

1. Ler o arquivo da pasta correspondente.
2. Apontar a linha/trecho exato da violação e explicar **por que** viola.
3. Propor a refatoração (sem aplicar ainda).
4. Quando autorizado, criar uma branch `fix/<sigla>` e aplicar a refatoração,
   criando arquivos auxiliares se necessário (ex.: módulos separados, classes
   abstratas, etc.).
