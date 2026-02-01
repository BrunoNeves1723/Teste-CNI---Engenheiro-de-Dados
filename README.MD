# Pipeline de Dados - IBGE (Arquitetura Medalhão)

Este projeto implementa um pipeline de engenharia de dados completo para consumo analítico de dados populacionais do IBGE.

## 📋 Descrição da Solução
A solução consome dados da API SIDRA (IBGE), processa as informações de população residente e disponibiliza uma visão analítica agregada por estado. O projeto foi desenvolvido no **Databricks** utilizando **PySpark** e segue a **Arquitetura Medalhão (Medallion Architecture)**.

## 🏗️ Estrutura do Pipeline
O fluxo de dados é organizado em três camadas:

1.  **Ingestão (Bronze):** Extração dos dados brutos da API (JSON) e persistência em formato Delta Lake. (Script: `CNI_IBGE_BRONZE.TXT`)
2.  **Tratamento (Silver):** Limpeza, renomeação de colunas e tipagem correta dos dados (Casting). (Script: `CNI_IBGE_PRATA.TXT`)
3.  **Consumo (Gold):** Agregação dos dados para análises de negócio (Média e Máxima por Estado). (Script: `CNI_IBGE_OURO.TXT`)

## 🚀 Como Executar
1.  Importe os arquivos da pasta `src/` para o seu Workspace no Databricks.
2.  Certifique-se de ter um cluster ativo.
3.  Execute os notebooks na ordem numérica (1 -> 2 -> 3).
4.  As tabelas serão criadas no esquema `default` do Hive Metastore.

## 🛠️ Decisões Adotadas
* **Delta Lake:** Utilizado para garantir transações ACID e performance.
* **PySpark:** Escolhido pela capacidade de processamento distribuído.
* **Requests:** Biblioteca padrão para conexão HTTP com a API.

## 📸 Evidência da Arquitetura
Abaixo, a comprovação da criação das tabelas nas três camadas (Bronze, Prata, Ouro):

![Evidência Medalhão](Evidência Medalhão - IBGE_CNI.png)