import pandas as pd
import numpy as np

df_vendas = pd.read_csv(r'C:\Users\pc-henrique\Documentos locais\Programação\Repositórios\RS-Analise-de-dados\vendas.csv')

# Primeiras linhas
print(df_vendas.head())
# Últimas linhas
print(df_vendas.tail())

# Verificando informações gerais do DF
print(df_vendas.info())

# Métricas gerais
print(df_vendas.describe())


print(df_vendas.head())
print()

# Criar uma coluna de Total Vendido (Quantidade * Preco_Unitario)
df_vendas['Total_Vendido'] = df_vendas['Quantidade'] * df_vendas['Preco_Unitario']

print(df_vendas.head())
print()
# Selecionar apenas as colunas Produto e Receita Total
print(df_vendas[['Produto','Total_Vendido']])

# Linhas onde a quantidade é maior que 20
print()
print(df_vendas[df_vendas['Quantidade']>20].head())

# Loc (selecionar as linhas e colunas por um rótulo Produto = 'Monitor')

print()
print(df_vendas.loc[df_vendas['Produto'] == 'Monitor', ['ID_Venda', 'Quantidade', 'Preco_Unitario']])
print()

# Iloc (selecionar as primeiras 3 linhas e as colunas de 1 a 3)

print(df_vendas.iloc[0:3, 1:4])

# Cálculos (Pandas e Numpy)
# Descobrir o faturamento (Receita Total)
print()
print(f'Receita Total de Vendas da Loja: {df_vendas['Total_Vendido'].sum():.2f}')

# Preço médio unitário dos produtos
print(f'O preço médio unitário dos produtos é: {df_vendas['Preco_Unitario'].mean():.2f}')

# Quantidade mínima e máxima de produtos vendidos
print(f'Quantidade mínima de produtos vendidos: {df_vendas['Quantidade'].min()}')
print(f'Quantidade máxima de produtos vendidos: {df_vendas['Quantidade'].max()}')