from sqlalchemy import create_engine
import pandas as pd

host = 'localhost' # 127.0.0.1
user = 'root'
password = ''
database = 'atividade_pedidos_aula2'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

try:
    df_clientes = pd.read_sql('clientes', engine)
    print(df_clientes.head())

    df_pedidos = pd.read_csv('tb_pedidos.csv')
    print(df_pedidos.head())

except Exception as e:
    print(f'Erro ao conectar banco: {e}')


#padronizando as infomrações
    
try:
    df_relacionados = pd.merge(df_clientes, df_pedidos, left_on= 'codigo_cliente', right_on= 'cliente_codigo')
    print(df_relacionados)
    # print(df_relacionados[['codigo_pedido', 'nome', 'cidade', 'data_pedido', 'valor']])

#Delimitando as variaveis
    df_relacionados = df_relacionados[['codigo_pedido', 'nome', 'cidade', 'data_pedido', 'valor']]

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