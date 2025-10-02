# Importando a biblioteca de upload e pandas
from google.colab import files
import pandas as pd

# Função para carregar o arquivo
uploaded = files.upload()

# Exibir o nome do arquivo carregado
for nome_arquivo in uploaded.keys():
    print(f'Arquivo carregado: {nome_arquivo}')

# Carregar a planilha com pandas
arquivo = list(uploaded.keys())[0]  # Pega o nome do arquivo carregado

# Ler o arquivo Excel (supondo que seja .xlsx)
# Agora que sabemos o nome das colunas, podemos ajustar a leitura corretamente

df = pd.read_excel(
    arquivo, 
    sheet_name=0,        # Primeiro aba (ajuste conforme necessário)
    skiprows=0,          # Não pular nenhuma linha no começo
    nrows=10,            # Ler as 10 primeiras linhas
    usecols=["A", "C"],  # Usar as colunas A e C pelo nome
    header=0             # Garantir que a primeira linha seja lida como cabeçalho
)

# Exibir o DataFrame
print(df)
