# 01 - Mini-Transform (ETL)

Script de limpeza e filtragem de dados escrito em Python puro, simulando a etapa de **Transformação (T)** de um pipeline ETL para notas fiscais.

## Regras de Negócio Implementadas
- **Filtragem:** Descarta registros com `valor <= 0` ou `status` diferente de `PAGA` (independentemente de maiúsculas/minúsculas).
- **Padronização:** Remove espaços em branco excedentes e aplica capitalização (`Title Case`) nos nomes de `cliente` (apenas após a filtragem, evitando processamento desnecessário) e letras maiúsculas em `status`.

## Como Executar
```bash
python mini_transform.py