from processamento_dados import Dados

path_json = 'data_raw/dados_empresaA.json'
path_csv = 'data_raw/dados_empresaB.csv'

# -------------------------- EXTRACT --------------------------
dados_empresaA = Dados(path_json, 'json')
print(dados_empresaA.dados)   

dados_empresaB = Dados(path_csv, 'csv')
print(dados_empresaB)         

# -------------------------- TRANSFORM --------------------------
key_mapping = {
    'Nome do Item': 'Nome do Produto',
    'Classificação do Produto': 'Categoria do Produto',
    'Valor em Reais (R$)': 'Preço do Produto (R$)',
    'Quantidade em Estoque': 'Quantidade em Estoque',
    'Nome da Loja': 'Filial',
    'Data da Venda': 'Data da Venda'
}

dados_empresaB.rename_columns(key_mapping)

print(dados_empresaB.nome_colunas)
print(dados_empresaA.nome_colunas)

print(dados_empresaA.qtd_linhas)
print(dados_empresaB.qtd_linhas)

dados_fusao = Dados.join(dados_empresaA, dados_empresaB)

print(dados_fusao.nome_colunas)   
print(dados_fusao.qtd_linhas)

# -------------------------- LOAD --------------------------
path_dados_combinados = 'data_processed/dados_combinados.csv'
dados_fusao.salvando_dados(path_dados_combinados)

print(path_dados_combinados)



# criei um pipeline de dados que atendeu a necessidade de unir dados de duas fontes pra fornecer pro time de bi, 
# O pipeline é reutilivável, no script criei funções que simplificavam o processo atraves da orientação a objeto, criei uma classe que representava o pipeline e simplificou mto o processo.
