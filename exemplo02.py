from sqlalchemy import create_engine
import pandas as pd

host = 'localhost' # 127.0.0.1
user = 'root'
password = ''
database = 'atividade_pedidos_aula2'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

query = """
SELECT
    p.codigo_pedido,
    c.nome,
    c.cidade,
    p.data_pedido,
    p.valor
FROM tb_pedidos p
INNER JOIN clientes c
    ON p.cliente_codigo = c.codigo_cliente

"""

try:
    #lendo as informações
    df_relacionados = pd.read_sql(query, engine)
    print(df_relacionados)

except Exception as e:
    print(f'Erro ao conectar banco: {e}')


try:
#Ordenar o dataframe por data
    df_relacionados_ordenados = df_relacionados.sort_values(by='data_pedido', ascending=False)
    print(df_relacionados_ordenados)

#filtro por coluna
    # df_curitiba = df_relacionados[df_relacionados['cidade'] == 'Curitiba'] #Mostra somente dados de curitiba

    df_sp_curitiba = df_relacionados[
        (df_relacionados['cidade'] == 'Curitiba') |
        (df_relacionados['cidade'] == 'Sao Paulo')]
    print(df_sp_curitiba)
 
 
except Exception as e:
    print(f'Erro ao padronizar as informações: {e}')


#obtendo medidas de tendencia central
try:
    import numpy as np
    array_valor = df_relacionados_ordenados['valor']

    media = np.mean(array_valor)
    mediana = np.median(array_valor)
    distancia_media_mediana = (media - mediana) / mediana    
    
    print('\nMedidas Centrais')
    print(f'Média: {media: .2f}')
    print(f'Mediana: {mediana: .2f}')
    print(f'Distancia média mediana: {distancia_media_mediana:.3f}')


except Exception as e:
    print(f'Erro ao verificar as informações: {e}')

# Calculando medidas estatísticas

try:
    q1 = np.quantile(array_valor, .25)
    q2 = np.quantile(array_valor, .50)
    q3 = np.quantile(array_valor, .75)

    print('\nMedidads de Posição:')
    print(f'Q1: {q1:.2f}')
    print(f'Q2: {q2:.2f}')
    print(f'Q3: {q3:.2f}')

except Exception as e:
    print(f'Erro ao verificar as informações: {e}')