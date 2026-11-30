from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class clientes:
    nome : str
    idade: int
    altura : float

ARQUIVO = 'dados_clientes.csv'
QUANTEDADE_CLIENTES = 2
lista_clientes = []


def salvar_cliente(novo_cliente):
    
    with open(ARQUIVO, 'a') as arquivo_cliente:
        for cliente in lista_clientes:
            arquivo_cliente.write(f'{cliente.nome},{cliente.idade},{cliente.altura}')
print('cliente salvo com sucesso!!!\n')

def ler_dados_clientes():
    lista_clientes.clear()
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_clientes.append(clientes(
                nome=nome, idade=int(idade), altura=float(altura)
            ))
    for cliente in lista_clientes:
        print(f'nome:{cliente.nome}')
        print(f'idade:{cliente.idade}')
        print(f'altura:{cliente.altura}')
        print('='*30)

novo_cliente = clientes(
    nome = input('digite seu nome:'),
    idade = int(input('digite sua idade:')),
    altura = float(input('digite sua altura:'))
)
lista_clientes.append(novo_cliente)

salvar_cliente(lista_clientes)
ler_dados_clientes()