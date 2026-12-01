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

# Simular valores ausentes dentro do DF
df_vendas_com_nan = df_vendas.copy()

df_vendas_com_nan.loc[df_vendas_com_nan.sample(frac=0.05).index,'Preco_Unitario'] = np.nan
df_vendas_com_nan.loc[df_vendas_com_nan.sample(frac=0.03).index, 'Quantidade'] = np.nan

# Verificar se existem valores ausentes
print(df_vendas_com_nan.isna().sum())
print()
# Preencher com a média os valores nulos da coluna Quantidade
df_vendas_preenchido = df_vendas_com_nan.copy()

media_qtd = df_vendas_preenchido['Quantidade'].mean()
print(media_qtd)

df_vendas_preenchido['Quantidade'] = (
    df_vendas_preenchido['Quantidade'].fillna(media_qtd)
)

df_vendas_preenchido.info()

# Remover os valores ausentes em Preço Unitário
df_vendas_limpo = df_vendas_preenchido.dropna(subset=['Preco_Unitario'])

df_vendas_limpo.info()
print()

print(df_vendas_limpo.head())

# Agrupar por produtos e calcular quantidade e receita total por produto
vendas_por_produto = df_vendas_limpo.groupby("Produto").agg(
    Quantidade_total=("Quantidade", "sum"),
    Total_Vendido =("Total_Vendido", "sum")
).reset_index()

print(vendas_por_produto)

# Ordenar por quantidade total o produto mais vendido
produto_mais_vendido = vendas_por_produto.sort_values(by="Quantidade_total", ascending=False).iloc[0]
print(produto_mais_vendido)
print()
# Ordenar por receita total o maior valor gerado
receita_maior = vendas_por_produto.sort_values(by="Total_Vendido", ascending=False).iloc[0]
print(receita_maior)
print()

df_produtos = pd.read_csv('produtos.csv')

print(df_produtos.head())

print(df_vendas_limpo.describe())

df_vendas_limpo['Data_Venda'] = pd.to_datetime(df_vendas_limpo['Data_Venda'])
print()

df_vendas_limpo.info()

# Analisar as vendas por mês
df_vendas_limpo['Mês_Venda'] = df_vendas_limpo['Data_Venda'].dt.month

print(df_vendas_limpo.head())

# Agrupar por mês
vendas_por_mes = df_vendas_limpo.groupby("Mês_Venda")['Total_Vendido'].sum().reset_index()
print(vendas_por_mes)
print()

# Combinar os dados de venda e produtos
print(df_produtos)

df_merge = pd.merge(df_vendas_limpo, df_produtos, on='Produto', how='left')

print(df_merge)
print()
# Análise de vendas por categoria (Receita Total por Categoria)

vendas_por_categoria = df_merge.groupby("Categoria")['Total_Vendido'].sum().reset_index()

print(vendas_por_categoria)
print()
# Filtragem dentro do DataFrame
print(df_merge.head())
print()
# Filtrar por coluna(Produto, Quantidade, Total Vendido)
df_colunas_filtradas = df_merge.filter(items=['Produto', 'Quantidade', 'Total_Vendido'])

print(df_colunas_filtradas)

# Filtragem mais avançada (Produto Teclado, quantidade > 10)
df_query = df_merge.query('Produto == "Teclado" and Quantidade > 10')
print()

print(df_query)