import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')
print(df.head())

# 2
bmi = df['weight'] / ((df['height'] / 100) ** 2) # calculando o indice de maca corporal = BMI = [weight (kg)] / [height (m)] ** 2
overweight = [] # cria uma lista vazia chamada overweight
for i in bmi: # percorre todos os valores em bmi 
    if i > 25:
        overweight.append(1) # se o i for maior que 25 significa que ela está acima do peso adicionando o número 1 a lista
    if i <= 25:
        overweight.append(0) # se o i for menor ou igual a 25 significa que ela está abaixo do peso adicionando o número 0 a lista
df['overweight'] = overweight
print(df['overweight'].head())

# 3
def normalize(x): # normalizando se x = 1 retorna 0 se x = outra coisa retorna 1
    if x == 1:
        return 0
    else:
        return 1

df['cholesterol'] = df['cholesterol'].map(normalize) # o map vai transformar os valores que forem igual a 1 em 0 e o restante em 1
df['gluc'] = df['gluc'].map(normalize)
print(df['cholesterol'].head())
print(df['gluc'].head())

# 4
def draw_cat_plot():
    # 5 transformando o dataframe de formato largo para longo, para facilitar a contagem e visualização
    df_cat = df.melt(id_vars = 'cardio', value_vars = ['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'], value_name='value') # usamos melt para ficar mais facil de agrupar os dados para o gráfico
    #id_vars mantem a colunaa cardio sem alterar, value_vars seleciona as colunas que eu quero transformar em uma única coluna de valores, value_name dá nome à coluna que vai guardar esses valores
    
    # 6 agrupando e contando as ocorrências de cada valor para cada variável e tipo de cardio
    df_cat = pd.DataFrame({'total':df_cat.groupby(['cardio', 'variable'])['value'].value_counts()}).reset_index()
    # dataframe transforma o resultado em dataframe com uma coluna chamada total ,groupby conta quantas vezes cada valor aparece para cada combinação de cardio e variable, reset_index transforma os índices em colunas para facilitar a organização

    # 7 criando o gráfico de barras
    catplot = sns.catplot(data=df_cat, x='variable', y='total', col='cardio', kind='bar', hue='value')
    # data=df_cat usa o dataframe que acabei de criar na 6, x='variable' representa que cada variavel vai no eixo x, y='total' retorna o número de ocorrências (os resultados da coluna total), col='cardio' cria graficos para cardio=0 e cardio=1, kind='bar' fala que o gráfico é de barras, hue='value' dá cores diferentes para quando é ruim e quando é bom

    # 8 salvando a figura do gráfico
    fig = catplot.fig 

    # 9 
    fig.savefig('catplot.png')
    return fig

    draw_cat_plot()


# 10
def draw_heat_map():
    # 11 filtrando os dados para remover valores inconsistentes ou outliers
    df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) & # pressão diastólica menor ou igual à sistólica
    (df['height'] >= df['height'].quantile(0.025)) & # remove os 2,5% menores valores de altura
    (df['height'] <= df['height'].quantile(0.975)) & # remove os 2,5% maiores valores de altura
    (df['weight'] >= df['weight'].quantile(0.025)) & # remove os 2,5% menores valores de peso
    (df['weight'] <= df['weight'].quantile(0.975)) # remove os 2,5% maiores valores de peso
    ]

    # 12 calculando a matriz de correlação entre todas as variáveis numéricas do dataframe filtrado
    corr = df_heat.corr()

    # 13 criando uma máscara para esconder a metade superior da matriz de correlação
    mask = np.triu(np.ones_like(df_heat.corr(), dtype=bool))

    # 14 criando a figura e os eixos para o heatmap
    fig, ax = plt.subplots()  # cria uma figura e um eixo vazio

    # 15 criando o heatmap com Seaborn
    sns.heatmap(data=corr, # matriz de correlação
                annot=True, # escreve os valores dentro das células
                fmt=".1f", # formato dos números com 1 casa decimal
                linewidth=.5, # largura das linhas entre células
                mask=mask, # aplica a máscara para esconder a metade superior
                annot_kws={'fontsize':6}, # tamanho da fonte dos números
                cbar_kws={"shrink": .7}, # reduz o tamanho da barra de cores
                square=False, 
                center=0, # centraliza a coloração em 0
                vmax=0.30); # valor máximo do gradiente de cor

    # 16
    fig.savefig('heatmap.png')
    return fig

    draw_heat_map()
