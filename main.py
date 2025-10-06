from typing import Dict, List, Tuple

# ------- Estruturas de Memoria -------

filmes: Dict[str, Dict[str, int | float | str]] = {}
clientes: Dict[str, Dict[str, str]] = {}
carrinhos: Dict[str, List[Tuple[str, int]]] = {}
locacoes: List[Dict[str, object]] = []


# --------- Utilitarios de Entrada ----------

def input_int(mensagem: str) -> int:  # solicita um input ao usuário, e recebe um inteiro
    while True:
        entrada = input(mensagem)  # mensagem de entrada do usuário
        try:
            valor = int(entrada)  # transforma a entrada em um valor inteiro
            return valor
        except ValueError:
            print("ERRO: Valor Inválido! Digite um Número inteiro")


def input_float(mensagem: str) -> float:
    while True:
        entrada = input(mensagem).replace(",", ".")
        try:
            valor = float(entrada)
            if valor < 0:
                print("O Valor nao pode ser negativo. Tente Novamente!")
            else:
                return valor
        except ValueError:
            print("ERRO: Valor Inválido! Digite um Número Válido")


def input_str_nao_vazia(mensagem: str) -> str:
    while True:
        entrada = input(mensagem)
        if entrada == "":
            print("Campo vazio. Digite e Tente Novamente!")
        else:
            return entrada


# --------- Menus -----------

def mostrar_menu_principal() -> None:  # somente executa, nao retorna nada, por isso o None
    while True:
        print("[1] Catálogo de Filmes")
        print("[2] Clientes")
        print("[3] Locações")
        print("[4] Relatórios")
        print("[0] Sair")

        opcao = input_int("Digite uma Opção: ")
        print()  # quebrando linha

        if opcao == 1:
            menu_filmes()

        elif opcao == 2:
            menu_clientes()

        elif opcao == 3:
            menu_locacoes()

        elif opcao == 4:
            menu_relatorios()

        elif opcao == 0:
            print("Saindo...")
            exit()  # finaliza sistema
        else:
            print("Opção Inválida! Tente Novamente!")


# ========= Inicio Menu Filmes ========
def menu_filmes() -> None:
    def cadastrar_filmes() -> None:
        print("=======Cadastro de Filmes========")
        codigo = input_str_nao_vazia("Digite o código do filme: ")

        if codigo in filmes:  # verifica se o código ja foi cadastrado em algum filme
            print("\nJá Existe um filme com esse código!")
            return  # retorna pra o começo da funcao

        titulo = input_str_nao_vazia("Título do Filme: ")
        categoria = input_str_nao_vazia("Categoria do Filme (Ex.: Ação, Drama, Infantil): ")

        try:
            preco_diaria = input_float("Preço da diária do filme: ")
            if preco_diaria <= 0:
                print("\nErro: O preço da diária não pode ser negativo")
                return

            qtd_disponivel = input_int("Quantidade disponivel: ")
            if qtd_disponivel <= 0:
                print("\nErro: Quantidade do filme não pode ser negativa\n")
                return

            # salvar filme no dicionario
            filmes[codigo] = {
                "titulo": titulo.capitalize(),
                "categoria": categoria.capitalize(),
                "preco_diaria": preco_diaria,
                "qtd_disponivel": qtd_disponivel
            }

            print("Filme cadastrado com sucesso!\n")


        except ValueError:
            print("\nERRO: valores números inválidos")

    def listar_filmes() -> None:
        if not filmes:
            print("\nNenhum Filme foi cadastrado.")
            return

        print("\nListando filmes ...")

        print("===Catálogo de Filmes===")
        for codigo, info in sorted(filmes.items(), key=lambda item: item[1]["titulo"].lower()):
            print(f"Código: {codigo}")
            print(f"Título: {info['titulo']}")
            print(f"Categoria: {info['categoria']}")
            print(f"Preço da Diária: R$ {info['preco_diaria']:.2f}")
            print(f"Quantidade disponível: {info['qtd_disponivel']}")
            print("---------------------------\n")

    def atualizar_estoque() -> None:
        codigo = input_str_nao_vazia("\nDigite o código do filme: ")
        if not codigo in filmes:
            print("Esse filme ainda não foi cadastrado.")
            return

        try:
            add_qtd = input_int("Digite a quantidade pra adicionar ou remover um filme: ")

        except ValueError:
            print("\nERRO: Quantidade Inválida")
            return

        novo_estoque = filmes[codigo]["qtd_disponivel"] + add_qtd  # adiciona ou remove ao novo estoque

        if novo_estoque < 0:
            print("ERRO: a quantidade não pode ficar negativa!")
            return

        filmes[codigo]["qtd_disponivel"] = novo_estoque
        print(f"Estoque do filme '{filmes[codigo]['titulo']}' atualizado para {novo_estoque}\n")

    def remover_filme() -> None:
        codigo = input_str_nao_vazia("Digite o código do filme que deseja remover: ")

        if codigo in filmes:
            #verifica se esse filme foi alugado
            if any(codigo in [item[0] for item in locacao["itens"]] for locacao in locacoes):
                print("ERRO: Este filme não pode ser removido, pois já foi alugado.")
                return

            filme_removido = filmes.pop(codigo)
            print(f"Filme {filme_removido['titulo']} removido com sucesso!")
        else:
            print("Filme não encontrado.")

    while True:
        print("====Menu Filmes====")
        print("[1] Cadastrar filme")
        print("[2] Listar filmes (ordenado por título)")
        print("[3] Atualizar estoque (± quantidade)")
        print("[4] Remover filme")
        print("[0] Voltar")

        opcao = input_int("Escolha uma opção: ")
        print()  # quebrando linha

        if opcao == 1:
            cadastrar_filmes()
        elif opcao == 2:
            listar_filmes()
        elif opcao == 3:
            atualizar_estoque()
        elif opcao == 4:
            remover_filme()
        elif opcao == 0:
            print("Retornando ao menu principal...\n")
            # Retorna pro menu Geral
            return mostrar_menu_principal()
        else:
            print("Opção Inválida, Digite um número válido!")


# ========= Fim Menu Filmes ========


# ======== Inicio Menu Clientes =======

def menu_clientes() -> None:
    def cadastrar_clientes() -> None:

        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")  # Solicita cpf para validar cadastro no bd

        if cpf in clientes:  # verifica se já possui cadastro
            print("\nEste cliente já possui cadastro!")
            return

        nome = input_str_nao_vazia("Digite o nome do cliente: ")
        telefone = input_str_nao_vazia("Digite o telefone do cliente: ")

        # cadastra cliente no dicionário
        clientes[cpf] = {
            "cpf": cpf,
            "nome": nome,
            "telefone": telefone
        }

        print(f"Cliente {nome} cadastrado com sucesso!")
        return menu_clientes()

    def listar_clientes() -> None:
        if not clientes:  # verifica se há clientes cadastrados
            print("Nenhum cliente foi cadastrado.")
            return

        for cpf, info in sorted(clientes.items(), key=lambda x: x[1]['nome']):
            print(f"Nome: {info['nome']}")
            print(f"CPF: {info['cpf']}")
            print(f"Telefone: {info['telefone']}")
            print("-" * 15)

    def remover_clientes() -> None:
        if not clientes:
            print("Nenhum cliente foi cadastrado.")
            menu_clientes()
            return

        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")

        if cpf in clientes:
            if any(locacao["cpf"] == cpf for locacao in locacoes):  # Verifica se o cliente tem locações registradas
                print("ERRO: Este cliente não pode ser removido, pois possui locações registradas.")
                return

            cliente_removido = clientes.pop(cpf)
            print(f"Cliente '{cliente_removido['nome']}' removido com sucesso!")
        else:
            print("Cliente não encontrado.")
            return

    while True:

        print("====Menu Clientes=====")
        print("[1] Cadastrar Clientes")
        print("[2] Listar Clientes")
        print("[3] Remover Clientes")  # Bloquear se houver locações em aberto
        print("[0} Voltar")

        opcao = input_int("Escolha uma opção: ")
        print()

        if opcao == 1:
            cadastrar_clientes()
        elif opcao == 2:
            listar_clientes()
        elif opcao == 3:
            remover_clientes()
        elif opcao == 0:
            print("Retornando ao menu principal...\n")
            return
        else:
            print("Opção Inválida, Digite um número válido!")


# ======== Fim Menu Clientes =======


# ======== Inicio Menu Locações =======

def menu_locacoes() -> None:
    def iniciar_locacao() -> None:
        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")
        if cpf not in clientes:
            print("ERRO: Cliente não cadastrado.\n")
            return

        carrinhos[cpf] = []  # zera ou cria um novo carrinho
        print("Carrinho iniciado/zerado com sucesso!")

    def adicionar_filme_ao_carrinho() -> None:
        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")
        if cpf not in clientes:
            print("ERRO: Cliente não cadastrado.\n")
            return

        codigo = input_str_nao_vazia("Digite o codigo do filme: ")
        if codigo not in filmes:
            print("ERRO: Esse Filme não existe.\n")
            return

        if filmes[codigo]['qtd_disponivel'] <= 0:
            print("ERRO: Esse filme não está mais disponível no momento.\n")
            return

        dias = input_int("Digite a quantidade de dias que deseja alugar o filme: ")

        if dias < 1:
            print("ERRO: A locação só pode ser feita apartir de 1 dia (24 horas).\n")
            return
        # caso não exista um carrinho do cpf, é criado um carrinho vazio com base no cpf
        carrinhos.setdefault(cpf, []).append((codigo, dias))
        print("Filme adicionado ao carrinho!")

    def remover_filme_carrinho() -> None:
        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")
        if cpf not in carrinhos or not carrinhos[cpf]:
            print("Carrinho Vazio ou Inexistente.")
            return
        codigo = input_str_nao_vazia("Digite o código do filme para remover do carrinho: ")
        novo_carrinho = [item for item in carrinhos[cpf] if item[0] != codigo]
        if len(novo_carrinho) == len(carrinhos[cpf]):
            print("ERRO: Esse filme não está no carrinho.\n")
        else:
            carrinhos[cpf] = novo_carrinho
            print("Filme removido com sucesso!")

    def ver_carrinho() -> None:
        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")
        if cpf not in carrinhos or not carrinhos[cpf]:
            print("Carrinho vazio")
            return
        subtotal = 0
        print("\nItens do carrinho:")
        print("COD | TÍTULO | DIAS | R$ DIA | R$ PARCIAL")
        for codigo, dias in carrinhos[cpf]:
            filme = filmes[codigo]
            preco = filme["preco_diaria"] * dias
            subtotal += preco
            print(f"{codigo} | {filme['titulo']} | {dias} | R${filme['preco_diaria']:.2f} | R${preco:.2f}")
            print(f"Subtotal: R${subtotal:.2f}")

    def finalizar_locacao() -> None:
        cpf = input_str_nao_vazia("Digite o CPF do cliente: ")
        if cpf not in carrinhos or not carrinhos[cpf]:
            print("Carrinho vazio")
            return

        subtotal = sum(filmes[c]["preco_diaria"] * d for c, d in carrinhos[cpf])
        desconto = input_int("Digite o desconto (%) [0-100]: ")
        if desconto < 0 or desconto > 100:
            print("ERRO: Desconto inválido.")
            return

        total = subtotal * (1 - desconto / 100)

        # Debitar estoque
        for codigo, _ in carrinhos[cpf]:
            filmes[codigo]["qtd_disponivel"] -= 1

        # Registro de locação

        locacao = {
            "cpf": cpf,
            "itens":[(c, d, filmes[c]["preco_diaria"]) for c, d in carrinhos[cpf]],
            "subtotal": subtotal,
            "total": total,

        }

        locacoes.append(locacao)

        # limpar carrinho
        carrinhos[cpf] = []
        print(f"Locação finalizada com sucesso! Total a pagar: R${total:.2f}")

    while True:
        print("===Menu Locações===")
        print("[1] Iniciar locação (cria/zera carrinho do cliente por CPF)")
        print("[2] Adicionar filme ao carrinho (informar dias)")
        print("[3] Remover filme do carrinho")
        print("[4] Ver carrinho (listar itens e subtotal estimado)")
        print("[5] Finalizar locação (aplica desconto %, debita estoque,registra histórico)")
        print("[0] Voltar")

        opcao = input_int("Escolha uma opção: ")
        print()


        if opcao == 1:
            iniciar_locacao()

        elif opcao == 2:
            adicionar_filme_ao_carrinho()

        elif opcao == 3:
            remover_filme_carrinho()

        elif opcao == 4:
            ver_carrinho()

        elif opcao == 5:
            finalizar_locacao()

        elif opcao == 0:
            print("Voltando ao menu principal...")
            return mostrar_menu_principal()

        else:
            print("Opção Inválida.")
    # ======== Fim Menu Locações =======

    # ======== Inicio Menu Relatórios =======

def menu_relatorios() -> None:
    def total_faturado() -> float:
        soma = 0.0

        for locacao in locacoes:
            soma += locacao["total"]
            return soma

        print(f"Total faturado: R${soma:.2f}")

    def ticket_medio_por_locacao() -> None:
        if not locacoes: # caso nao tenha locacao
            print("Nenhuma Locação Registrada.")
            return

        soma = 0
        for locacao in locacoes:
            soma += locacao["total"]

        ticket_medio = soma / len(locacoes) # soma de todas as locacoes / por quantidade de locacoes
        print(f"Ticket médio por locação: R${ticket_medio:.2f}")

    def filme_mais_alugado() -> None:
        if not locacoes:
            print("Nenhum filme foi alugado ainda.")
            return

        contagem = {}

        for locacao in locacoes:
            for codigo, _ in locacao["itens"]: # itens= lista de (codigo, dias)
                contagem[codigo] = contagem.get(codigo, 0) + 1

        #codigo com maior contagem

        codigo_mais_alugado = max(contagem, key=contagem.get)
        quantidade = contagem[codigo_mais_alugado]

        filme_mais_alugado = filmes[codigo_mais_alugado]["titulo"]
        print(f"Filme mais alugado: '{filme_mais_alugado}' alugado {quantidade} vezes")

    def estoque_baixo() -> None:

        limiar = input_int("Digite oLimite de estoque: ")

        filmes_baixos = [
            (codigo, dados) for codigo, dados in filmes.items()
            if dados ["qtd_disponivel"] <= limiar

        ]

        if not filmes_baixos:
            print(f"Nenhum filme com estoque menor ou igual a {limiar}.")
            return

        #ordena qntd disponivel de menor pra maior
        filmes_baixos.sort(key=lambda x: x[1]["qtd_disponivel"])

        print(f"Filmes com estoque menor ou igual a {limiar}.")
        for codigo, dados in filmes_baixos:
            print(f" - {dados['titulo']} (Código: {codigo}) -> {dados['qtd_disponivel']}")




    while True:
        print("===Menu Relatorios===")
        print("[1] Total faturado")
        print("[2] Ticket médio por locação")
        print("[3] Filme mais alugado (por contagem)")
        print("[4] Estoque baixo (limiar definido pelo usuário)")
        print("[0] Voltar")

        opcao = input_int("Escolha uma opção: ")
        print()

        if opcao == 1:
            total_faturado()

        elif opcao == 2:
            ticket_medio_por_locacao()

        elif opcao == 3:
            filme_mais_alugado()

        elif opcao == 4:
            estoque_baixo()

        elif opcao == 0:
            print("Voltando ao menu principal...")
            return mostrar_menu_principal()
    # ======== Fim Menu Relatórios =======
mostrar_menu_principal()
