users = {}

# FUNÇÕES DE LOGIN E CADASTRO #

def login():
    while True:
        user_name = input('Digite seu nome de usuário: ').strip()
        password = input('Digite sua senha: ').strip()
        
        if user_name in users and users[user_name] == password:
            print('Login bem-sucedido!')
            break
        else:
            print('Usuário ou senha incorretos. Tente novamente.')


def register():
    while True:
        user_name = input('Digite seu nome de usuário: ').strip()
        password = input('Digite sua senha: ').strip()
        confirm_password = input('Confirme sua senha: ').strip()

        if len(user_name) > 3 and password == confirm_password:
            users[user_name] = password
            print('Cadastro bem-sucedido!')
            break
        else:
            print('Erro no cadastro. Tente novamente.')

stock = {}

#FUNÇÕES DE GERENCIAMENTO DE ESTOQUE (CADASTRO, ENTRADA, SAÍDA E CONSULTA)#

def register_product():
    name_product = input('Digite o nome do produto: ').upper().strip()
    
    if name_product in stock:
        print(f'Produto \'{name_product}\' já cadastrado no estoque.')
    else:
        stock[name_product] = 0
        print(f'Produto \'{name_product}\' cadastrado!')

def entry_product():
    name_product = input('Digite o nome do produto: ').upper().strip()
    while True:
        try:
            qtd = int(input('Quantidade: '))
            break
        except ValueError:
            print('Quantidade inválida. Digite um número.')

    if name_product in stock:
        stock[name_product] += qtd
        print(f'Entrada de {qtd} unidades do produto {name_product} realizada!')
    else:
        print(f'Produto \'{name_product}\' não encontrado no estoque.')

def sell_product():
    name_product = input('Digite o nome do produto: ').upper().strip()
    while True:
        try:
            qtd = int(input('Quantidade: '))
            break
        except ValueError:
            print('Quantidade inválida. Digite um número.')

    if name_product in stock and stock[name_product] >= qtd:
        stock[name_product] -= qtd
        print(f'Venda de {qtd} unidades do produto {name_product} realizada!')
    else:
        print(f'Produto \'{name_product}\' não encontrado no estoque ou quantidade insuficiente.')

def consult_stock():
    print('-'*20 + 'ESTOQUE' + '-'*20)

    if not stock:
        print('Estoque vazio.')
    else:
        for name_product, qtd in stock.items():
            print(f'Produto: {name_product}, Quantidade: {qtd}')
        print('-'*47)

# ACESSO AO SISTEMA #

while True:
    print('1 - Login')
    print('2 - Cadastro')

    try:
        opcao = int(input('Opção: '))
    except ValueError:
        print('Opção inválida. Digite um número.')
        continue

    if opcao == 1:
        login()
        break
    elif opcao == 2:
        register()

# MENU DE OPÇÕES #    

while True:
    print('\n1 - Cadastrar produto')
    print('2 - Entrada de produto')
    print('3 - Venda de produto')
    print('4 - Consultar estoque')
    print('5 - Sair')

    try:
        opcao = int(input('Opção: '))
    except ValueError:
        print('Opção inválida. Digite um número.')
        continue

    if opcao == 1:
        register_product()
    elif opcao == 2:
        entry_product()
    elif opcao == 3:
        sell_product()
    elif opcao == 4:
        consult_stock()
    elif opcao == 5:
        break

