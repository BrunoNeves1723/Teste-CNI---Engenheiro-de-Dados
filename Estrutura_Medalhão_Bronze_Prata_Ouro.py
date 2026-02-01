# Databricks notebook source
# DBTITLE 1,Cell 1
import requests

# Buscar dados da API
resposta = requests.get("https://apisidra.ibge.gov.br/values/t/6579/n3/all/p/all/v/all")
data = resposta.json()  # Lista de dicionários

# Remover o primeiro elemento (metadados)
registros = data[1:]
df = spark.createDataFrame(registros)

# Salvar na camada bronze como tabela Delta
# Use um nome simples para evitar problemas de permissão
# Execute com o cluster ativo

# Salvar como tabela Delta
# Se já existir, será sobrescrita

df.write.format("delta").mode("overwrite").saveAsTable("bronze_ibge_6579")

# Exibir as primeiras linhas da tabela bronze
display(spark.table("bronze_ibge_6579").limit(5))

# COMMAND ----------

# DBTITLE 1,Criar camada prata (silver) a partir da bronze
from pyspark.sql.functions import col

# Ler dados da camada bronze
df_bronze = spark.table("bronze_ibge_6579")

# Exemplo de limpeza: remover linhas com valores nulos em colunas principais
# (Adapte conforme sua necessidade)
df_silver = df_bronze.dropna()

# Exemplo de conversão de tipos (adapte para suas colunas)
# Aqui, tentamos converter colunas numéricas para inteiro
for coluna in ["V", "D1C", "D2C", "D3C"]:
    if coluna in df_silver.columns:
        df_silver = df_silver.withColumn(coluna, col(coluna).cast("int"))

# Salvar como tabela Delta na camada prata
df_silver.write.format("delta").mode("overwrite").saveAsTable("silver_ibge_6579")

# Exibir as primeiras linhas da tabela prata
display(spark.table("silver_ibge_6579").limit(5))

# COMMAND ----------

# DBTITLE 1,Criar camada gold (gold) a partir da silver
from pyspark.sql.functions import sum

# Ler dados da camada prata
df_silver = spark.table("silver_ibge_6579")

# Exemplo de agregação: soma dos valores por nome do Estado (D1N)
df_gold = df_silver.groupBy("D1N").agg(sum("V").alias("soma_valor"))

# Salvar como tabela Delta na camada gold, permitindo sobrescrever o schema
df_gold.write.format("delta").option("overwriteSchema", "true").mode("overwrite").saveAsTable("gold_ibge_6579")

# Exibir as primeiras linhas da tabela gold
display(spark.table("gold_ibge_6579").limit(5))