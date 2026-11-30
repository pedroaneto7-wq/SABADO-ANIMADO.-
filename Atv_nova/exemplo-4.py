from dataclasses import dataclass
import os
os.system('cls')
ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome : str
    email:str
    telefone :str
    

def salvar_cliente():
    print('\n==CASTRAR CLIENTE ==')
    try:
        cadastrar = Cliente(
        nome =input('digite seu nome: '),
        email =input('digite seu email: '),
        telefone=input('digite seu telefone: ')
    )
    except ValueError:
        print('algum dado informado não estão correto, tente novamente!!!')
        
        with open(ARQUIVO, 'a') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}')
print('cliente castrado com sucessoo')

# FUNÇÃO PARA ACESSAR OS DADOS DE TODOS OS CLIENTES NO ARQUIVO GESTAO_CLIENTE.CSV.   
def mostrar_todos_clientes():
    print('\n== TODOS OS CLIENTES ==')
    lista_clientes = []
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, email, telefone = linha.strip().split(',')
            lista_clientes.append(Cliente(nome,email,telefone))
    for cliente in lista_clientes:
        print(f'nome:{cliente.nome}')
        print(f'E-mail:{cliente.email}')
        print(f'telefone:{cliente.telefone}')
        print('='*30)
while True:
    print('''
=== GESTÃO DE CLIENTES ===
1  -  CADASTRAR CLIENTE
2  -  EXIBIR TODOS OS CLIENTES
3  -  SAIR
''')
    try:
        opcao = int(input('digite a opção desejada:'))
        print()
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                exit()
            case _:
            
                print('pção invalida, tente novamente!!!')
    except ValueError:
        print('Formato errado de resposta, tente novamente....')
    input('pressione uma tecla para continuar.....')
    os.system('cls')
    
