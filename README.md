# Apotecary

Sistema de busca de antidotos inspirado em "The Apothecary Diaries"
(Kusuriya no Hitorigoto). O foco do projeto e demonstrar varias
implementacoes de busca binaria com orientacao a objetos.

**Destaques**
- Catalogo de antidotos com dados simulados
- Busca binaria iterativa e recursiva
- Variacoes de lower/upper bound para prefixo e faixa de toxicidade
- CLI simples para demonstracao

**Estrutura**
- `src/apotecary/models.py` modelos de dados
- `src/apotecary/catalog.py` organizacao e ordenacao
- `src/apotecary/search.py` estrategias de busca
- `src/apotecary/cli.py` interface de linha de comando

**Como executar**
1. Crie o ambiente e instale em modo editavel:
```
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -e .
```
2. Rode o CLI:
```
apotecary
```

**Testes**
```
python -m unittest
```

## Observacao
Este projeto e apenas uma simulacao educativa.
