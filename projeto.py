'''
============================================================
              SISTEMA DE BILHETERIA DE CINEMA
============================================================

ALUNOS ENVOLVIDOS:

Nome: Augusto Rafael da Silva Moutinho
RA: 0220482623036

Nome: Arlei Rosa Dos Santos Junior
RA:0220482623035

Nome: Leticia Cristina Moutinho
RA:0220482623033
'''

#Senha meramente ilustrativa, podendo ser alterada apenas no código fonte.
senha_admin = "admin123"

# ============================================================
# CADASTRO DAS POLTRONAS
# ============================================================

# Sala 1: 50 lugares, 10 fileiras com 5 poltronas cada.
poltronas_sala1 = [
    ["A1", "A2", "A3", "A4", "A5"],
    ["B1", "B2", "B3", "B4", "B5"],
    ["C1", "C2", "C3", "C4", "C5"],
    ["D1", "D2", "D3", "D4", "D5"],
    ["E1", "E2", "E3", "E4", "E5"],
    ["F1", "F2", "F3", "F4", "F5"],
    ["G1", "G2", "G3", "G4", "G5"],
    ["H1", "H2", "H3", "H4", "H5"],
    ["I1", "I2", "I3", "I4", "I5"],
    ["J1", "J2", "J3", "J4", "J5"],
]

# Sala 2: 35 lugares, 5 fileiras com 7 poltronas cada.
poltronas_sala2 = [
    ["A1", "A2", "A3", "A4", "A5", "A6", "A7"],
    ["B1", "B2", "B3", "B4", "B5", "B6", "B7"],
    ["C1", "C2", "C3", "C4", "C5", "C6", "C7"],
    ["D1", "D2", "D3", "D4", "D5", "D6", "D7"],
    ["E1", "E2", "E3", "E4", "E5", "E6", "E7"],
]

# Sala 3: 20 lugares, 4 fileiras com 4 poltronas cada.
poltronas_sala3 = [
    ["A1", "A2", "A3", "A4", "A5"],
    ["B1", "B2", "B3", "B4", "B5"],
    ["C1", "C2", "C3", "C4", "C5"],
    ["D1", "D2", "D3", "D4", "D5"],
]

# ============================================================
# CADASTRO DAS SALAS
# ============================================================

# Cada sala é representada por um dicionário contendo:
# nome do filme, horário de exibição, as poltronas e a lista de poltronas ocupadas

sala_1 = {
    "filme": "Shrek 5",
    "horario": "18:30",
    "poltronas": poltronas_sala1,
    "ocupadas": [],
    "capacidade": 50,
}

sala_2 = {
    "filme": "Vingadores: Doutor Destino",
    "horario": "17:00",
    "poltronas": poltronas_sala2,
    "ocupadas": [],
    "capacidade": 35,
}

sala_3 = {
    "filme": "Jumanji: Mundo Real",
    "horario": "21:00",
    "poltronas": poltronas_sala3,
    "ocupadas": [],
    "capacidade": 20,
}

# Dicionário principal que reúne as três salas.

salas = {
    1: sala_1,
    2: sala_2,
    3: sala_3,
}

# ============================================================
# CADASTRO DOS PREÇOS
# ============================================================

# Dicionário que armazena os valores dos preços dos ingressos.

precos = {
    "inteira": 24,
    "meia": 12,
    "vip": 30,
}

# ============================================================
# HISTÓRICO DE VENDAS
# ============================================================

# Lista responsável por armazenar o histórico de vendas.
vendas = []

def alterar_preco():
    '''
    Função que permite o administrador alterar os preços de cada categoria de ingresso.
    Os preços da inteira, meia-entrada e vip são independentes.
    '''
    valida_tipo = False
    while valida_tipo == False:
        print("ESCOLHA A CATEGORIA DE INGRESSO:")
        print("- Inteira.")
        print("- Meia.")
        print("- VIP.")
        print("\nA opção deve ser escrita com letras minusculas.")
        tipo = input("Escolha uma opção: ")
        if tipo == "inteira":
            valida_tipo = True
            print(f'Preço atual do ingresso: R$ {precos[tipo]:.2f}')
            precos[tipo] = float(input("Digite o novo valor do ingresso: R$ "))
        elif tipo == "meia":
            valida_tipo = True
            print(f'Preço atual do ingresso: R$ {precos[tipo]:.2f}')
            precos[tipo] = float(input("Digite o novo valor do ingresso: R$ "))
        elif tipo == "vip":
            valida_tipo = True
            print(f'Preço atual do ingresso: R$ {precos[tipo]:.2f}')
            precos[tipo] = float(input("Digite o novo valor do ingresso: R$ "))
        else:
            print("Opção inválida!\nTente novamente.")
    print(f'O valor foi alterado para: R$ {precos[tipo]:.2f}')

# ============================================================
# FUNÇÃO PARA ALTERAR AS INFORMAÇÕES DAS SALAS
# ============================================================

def alterar_sala():
    '''
    Permite ao administrador alterar o filme ou o horário de uma sala.
    Assim que uma das informações são alteradas, todas as poltronas são liberadas.
    '''
    validacao = False
    while validacao == False:
        sala = int(input("Escolha a sala: "))
        if sala >= 1 and sala <= 3:
            print("\nESCOLHA A INFORMAÇÃO A SER ALTERADA:")
            print("1) Filme.")
            print("2) Horário de exibição.")
            print("0) Sair")
            opcao = int(input("Digite a opção escolhida: "))
            if opcao == 1:
                validacao = True
                print(f'FILME: {salas[sala]["filme"]}')
                salas[sala]["filme"] = input("Digite o novo filme a ser exibido: ")
                salas[sala]["ocupadas"].clear()
                print("Informação alterada com sucesso!")
            elif opcao == 2:
                validacao = True
                print(f'HORÁRIO DE EXIBIÇÃO: {salas[sala]["horario"]}')
                salas[sala]["horario"] = input("Digite o novo horário de exibição: ")
                salas[sala]["ocupadas"].clear()
                print("Informação alterada com sucesso!")
            elif opcao == 0:
                validacao = True
                return
            else:
                print("Opção inválida!\nTente novamente.")

        else:
            print("Número de sala inválido!")

# ============================================================
# FUNÇÃO PARA REGISTRAR UMA VENDA
# ============================================================

def registrar_venda(sala, poltrona, ingressos, data, total, valores_ingressos):
    '''
    Registra uma compra na lista de histórico de vendas.
    
    Parâmetros:
    sala - número da sala;
    poltrona - lista de poltronas compradas.
    ingresso - lista com as categorias dos ingreços.
    data - data escolhida pelo cliente.
    total - valor total da compra.
    valores_ingressos - valores individuais dos ingressos vendidos.
    '''
    venda = {
        "sala": sala,
        "filme": salas[sala]["filme"],
        "poltronas": poltrona,
        "ingressos": ingressos,
        "valores_ingressos": valores_ingressos,
        "quantidade": len(ingressos),
        "valor": total,
        "data": data,
    }

    vendas.append(venda)

# ============================================================
# FUNÇÃO PARA CONSULTAR O FATURAMENTO
# ============================================================

def consultar_faturamento():
    """
    Exibe o histórico de vendas e calcula o faturamento do cinema.
    Também apresenta a quantidade vendida, o faturamento e a média
    de valor para cada categoria de ingresso.
    """
    # Acumuladores usados para calcular os valores de todas as vendas.
    faturamento_total = 0
    quantidade_inteira = 0
    faturamento_inteira = 0
    quantidade_meia = 0
    faturamento_meia = 0
    quantidade_vip = 0
    faturamento_vip = 0

    # Percorre cada compra registrada no histórico.
    for venda in vendas:
        faturamento_total += venda["valor"]

         # O índice relaciona cada categoria ao valor individual do ingresso.
        indice = 0
        for ingresso in venda["ingressos"]:
            if ingresso == "inteira":
                quantidade_inteira += 1
                faturamento_inteira += venda["valores_ingressos"][indice]
            elif ingresso == "meia":
                quantidade_meia += 1
                faturamento_meia += venda["valores_ingressos"][indice]
            elif ingresso == "vip":
                quantidade_vip += 1
                faturamento_vip += venda["valores_ingressos"][indice]
            indice += 1

        print("\n====== INFORMAÇÕES DA VENDA ======")
        print(f'DATA DA COMPRA: {venda["data"]}')
        print(f'SALA: {venda["sala"]}')
        print(f'FILME: {venda["filme"]}')
        print(f'POLTRONAS VENDIDAS: \n{venda["poltronas"]}')
        print(f'QUANTIDADE DE INGRESSOS: {venda["quantidade"]}')
        print(f'TIPOS DE INGRESSO:\n  {venda["ingressos"]}')
        print(f'VALOR TOTAL: {venda["valor"]:.2f}')
        print("==================================")

# Evita divisão por zero quando nenhuma unidade de uma categoria foi vendida.
    if quantidade_inteira == 0:
        media_inteira = 0
    else:
        media_inteira = faturamento_inteira / quantidade_inteira
    if quantidade_meia == 0:
        media_meia = 0
    else:
        media_meia = faturamento_meia / quantidade_meia
    if quantidade_vip == 0:
        media_vip = 0
    else:
        media_vip = faturamento_vip / quantidade_vip

     # Apresenta o resumo financeiro após percorrer todo o histórico.
    print("\n====== DETALHES DO FATURAMENTO ======")
    print(f'FATURAMENTO TOTAL: R$ {faturamento_total:.2f}')
    print("-------------------------------------")
    print("INGRESSOS INTEIROS:")
    print(f'QUANTIDADE VENDIDA: {quantidade_inteira}')
    print(f'FATURAMENTO: R$ {faturamento_inteira:.2f}')
    print(f'MÉDIA POR INGRESSO: R$ {media_inteira:.2f}')
    print("-------------------------------------")
    print("INGRESSOS MEIA-ENTRADA:")
    print(f'QUANTIDADE VENDIDA: {quantidade_meia}')
    print(f'FATURAMENTO: R$ {faturamento_meia:.2f}')
    print(f'MÉDIA POR INGRESSO: R$ {media_meia:.2f}')
    print("-------------------------------------")
    print("INGRESSOS VIP:")
    print(f'QUANTIDADE VENDIDA: {quantidade_vip}')
    print(f'FATURAMENTO: R$ {faturamento_vip:.2f}')
    print(f'MÉDIA POR INGRESSO: R$ {media_vip:.2f}')
    print("=====================================")

# ============================================================
# FUNÇÃO PARA EXIBIR O MAPA DE POLTRONAS
# ============================================================

def exibir_poltronas(x, poltronas_selecionadas):
    '''
    Exibe o mapa de poltronas da sala escolhida.

    Parâmetros:
    x - número da sala que será exibida.
    poltronas_selecionadas - poltronas escolhidas durante a compra atual.
    '''
    
    texto = "MAPA DE POLTRONAS"
    legenda = "LEGENDA"
    print(f'{texto:=^40}')
    for fileira in salas[x]["poltronas"]:
        for poltrona in fileira:
            if poltrona in salas[x]["ocupadas"]:
                ocupado = "XX"
                print(f'[{ocupado}]', end="  ")

            elif poltrona in poltronas_selecionadas:
                selecionado = "**"
                print(f'[{selecionado}]', end="  ")
            else:
                print(f'[{poltrona}]', end="  ")
        print()
    print(f'{legenda:=^40}')
    print("[XX] Poltrona ocupada.\n[**] Poltrona selecionada.")
    print("=======================================\n")

# ============================================================
# FUNÇÃO PARA CONSULTAR AS SALAS
# ============================================================

def consultar_sala():
    '''
    Exibe as informações das salas, incluindo capacidade, ocupação
    e disponibilidade das poltronas.
    Também permite acessar a função de alteração da sessão.
    '''
    print("\n====== INFORMAÇÕES DAS SALAS ======")

    for numero in salas:
        print(f'Sala: {numero}')
        print(f'Filme: {salas[numero]["filme"]}')
        print(f'Horário: {salas[numero]["horario"]}')

        # Calcula quantas poltronas estão ocupadas e quantas continuam livres.
        ocupadas = len(salas[numero]["ocupadas"])
        capacidade = salas[numero]["capacidade"]
        disponiveis = capacidade - ocupadas
        porcentagem = (ocupadas/capacidade) * 100

        print(f'Capacidade total: {capacidade}')
        print(f'Poltronas ocupadas: {ocupadas}')
        print(f'Poltronas disponíveis: {disponiveis}')
        print(f'Ocupação: {porcentagem:.2f}%')
        exibir_poltronas(numero, [])
    print("\nDeseja alterar alguma informação?")
    alterar = input('Digite "s" para sim e "n" para não: \n')
    if alterar == "s":
        alterar_sala()
    else:
        return
        
# ============================================================
# FUNÇÃO DA ÁREA DO CLIENTE
# ============================================================

def area_cliente(x):
    '''
    Responsável pelo atendimento ao cliente.
    Parâmetro x - número da sala que o cliente deseja consultar.

    '''
    # Listas temporárias que reunem os dados da compra antes de registrar a venda.
    ingressos = []      # Armazena os tipos de ingressos escolhidos pelo cliente.
    poltronas_selecionadas = []     # Lista temporária para armazenar as poltronas selecionadas.
    valores_ingressos = []         # Lista responsável por amazenar os precos dos ingressos.

    # Verifica se o número da sala informado é válido.
    if x <= 3 and x >= 1:

        # Exibe as informações da sala escolhida
        print(f'\nFilme a ser exibido: {salas[x]["filme"]}')
        print(f'Horário de exibição: {salas[x]["horario"]}')
        # Chama a função para exibir o mapa de poltronas.
        exibir_poltronas(x, poltronas_selecionadas)

        # Pergunta ao cliente se ele deseja realizar a compra do ingresso.
        print("Deseja prosseguir para a compra do ingresso?")
        prosseguir = input("Digite 's' para sim e 'n' para não: ")

        # Verifica se o cliente deseja ou não prosseguir com a compra.
        if prosseguir == 's':
            continuar = "s"
            # Repete o processo enquanto o cliente quiser selecionar poltronas para a mesma compra.
            while continuar == "s":
                poltrona_encontrada = False
                poltrona = str(input("Digite a poltrona desejada: "))

                # Verifica se a poltrona informada existe na sala.
                for fileira in salas[x]["poltronas"]:
                    if poltrona in fileira:
                        poltrona_encontrada = True

                if poltrona_encontrada == True:
                    # Verifica se a poltrona selecionada já está ocupada ou se já foi selecionada.
                    if poltrona in salas[x]["ocupadas"] or poltrona in poltronas_selecionadas:
                            print("Poltrona ocupada!")              # Avisa o cliente que a poltrona já está ocupada.
                    else:
                        # Se a poltrona estiver livre adiciona seu valor na lista temporária.
                        print("Poltrona reservada com sucesso!\n")
                        poltronas_selecionadas.append(poltrona)
                else:
                    print("Poltrona inválida!")    #Caso o código de poltrona digitado não exister, notifica o cliente.

                # Chama a função para exibir o mapa de poltronas atualizado.
                exibir_poltronas(x, poltronas_selecionadas)
                print("Deseja reservar outra poutrona?")
                continuar = str(input("Digite 's' para sim e 'n' para não: \n"))
            if len(poltronas_selecionadas) == 0:
                print("Nenhum poltrona selecionada.\nCompra cancelada.")
                return

            #Verifica a sala escolhida.
            if x == 1 or x == 2:        # Salas 1 e 2 permitem apenas ingressos inteiros e meia-entrada.
                for poltrona in poltronas_selecionadas:
                    tipo_valido = False     # Variável responsável pelo loop de verificação do tipo de ingresso.
                    # Apresenta os tipos de ingressos e os preços.
                    print("\nTipo de ingresso:")
                    print(f"1) Inteira - R$ {precos["inteira"]:.2f}")
                    print(f"2) Meia - R$ {precos["meia"]:.2f}")

                    # Solicita o tipo de ingresso de cada poltrona para o cliente.
                    # Repete o processo enquanto o tipo de ingresso não for válido.
                    while tipo_valido == False:
                        print("\nO tipo do ingresso deve ser escrito em letras minusculas.")
                        tipo_ingresso = input(f"Digite o tipo de ingresso para {poltrona}: \n")
                        if tipo_ingresso == "inteira" or tipo_ingresso == "meia":
                            tipo_valido = True
                            ingressos.append(tipo_ingresso)
                            valores_ingressos.append(precos[tipo_ingresso])
                        else:
                            print("Tipo de ingresso inválido!")

            # Sala 3 trabalha exclusivamente com ingressos VIP.
            else:
                # Seleciona automaticamente o tipo de ingresso para a sala.
                print("\nTipo de ingresso:")
                print(f"VIP - R$ {precos["vip"]:.2f}")
                for poltrona in poltronas_selecionadas:
                    tipo_valido = False
                    ingressos.append("vip")
                    valores_ingressos.append(precos["vip"])

            # Acumulador criado para somar os valores dos ingressos.
            total = 0

            # Verifica a lista de ingressos e soma os valores do dicionário ao acumulador para cada item da lista.
            for valor in valores_ingressos:
                total += valor

            pagamento_valido = False    #Controla a validação do pagamento, responsável pelo loop.

            # Solicita o valor utilizado para o pagamento.
            # Repete o processo enquanto o pagamente for insuficiente.
            while pagamento_valido == False:
                pagamento = float(input("\nDigite o valor utilizado para o pagamento: "))
                if pagamento >= total:
                    troco = pagamento - total   # Calcula o troco.
                    pagamento_valido = True     # Valida o pagamento.
                else:
                    print("\nO valor informado é insuficiente para a realização do pagamento.")

            # Solicita ao cliente a data que ira assistir ao filme.
            print("\nEscolha uma data de exibição no formato DD/MM/AAAA:")
            data = str(input(""))

            registrar_venda(x, poltronas_selecionadas, ingressos, data, total, valores_ingressos)

            # Emite o comprovante de compra para cada poltrona, contendo:
            # Nome do filme, sala de exibição, data escolhida, horário, poltrona, valor total da compra realizada, valor pago e troco.
            for poltrona in poltronas_selecionadas:
                print("\n====== COMPROVANTE DE COMPRA ======")
                print('Filme: '+ salas[x]["filme"])
                print('Sala: '+ str(x))
                print('Data: ' + str(data))
                print('Horário: '+ salas[x]["horario"])
                print('Poltrona: ' + poltrona)
                print(f'Valor total da compra: R$ {total:.2f}')
                print(f'Valor total pago: R$ {pagamento:.2f}')
                print(f'Troco a ser devolvido: R$ {troco:.2f}')
                print("===================================\n")

            # Após a compra, registra as poltronas selecionadas na lista de poltronas ocupadas da sala.
            for ocupadas in poltronas_selecionadas:
                salas[x]["ocupadas"].append(ocupadas)

        # Encerra a função caso o cliente desista da compra.
        else:
            return
    # Informa quando o número da sala não existe.
    else:
        print("O número de sala escolhida não existe.")


# ============================================================
# FUNÇÃO DA ÁREA DO ADMINISTRADOR
# ============================================================

def area_admin():
    '''
    Solicita a senha do administrador e apresenta o menu administrativo.
    O menu permanece em execução até que o administrador escolha sair.
    '''
    # Primeiro laço: solicita a senha até que ela seja informada corretamente.
    validation = False
    while validation == False:
        senha = input("Digite a senha: ")
        if senha == senha_admin:
            validation = True
        else:
            print("SENHA INVÁLIDA!")
    # Segundo laço: mantém o menu administrativo disponível após cada operação.
    while True:
        print("\n====== ÁREA DO ADMINISTRADOR ======\n")
        print("1) Consultar informações das salas.")
        print("2) Consultar faturamento.")
        print("3) Alterar preços dos ingressos.")
        print("0) Voltar ao menu principal.")
        print("\n===================================\n")
        menu = int(input("Digite a opção escolhida: "))
        if menu == 1:
            consultar_sala()
        elif menu == 2:
            consultar_faturamento()
        elif menu == 3:
            alterar_preco()
        elif menu == 0:
            return
        else:
            print("Opção inválida!\nTente novamente.")

# ============================================================
# FUNÇÃO DO MENU PRINCIPAL
# ============================================================

def menu_principal():
    '''
    Responsável por direcionar o usuário para a área desejada.
    '''
    #Mantém o menu em execução até o usuário desejar encerrar o programa.
    while True:
        print("\n====== BILHETERIA DE CINEMA ======\n") 
        print("1) Comprar ingressos")
        print("2) Área do administrador")
        print("0) Sair\n")

        # Solicita ao usuário a opção desejada no menu.
        opcao = int(input("Escolha a área que quer acessar: "))

        # Encaminha o usuário para a área de cliente.
        if opcao == 1:
            print(f"1) SALA 1 |FILME: {salas[1]["filme"]} | HORÁRIO: {salas[1]["horario"]} ")
            print("==============================================================")
            print(f"2) SALA 2 |FILME: {salas[2]["filme"]} | HORÁRIO: {salas[2]["horario"]}")
            print("==============================================================")
            print(f"3) SALA 3 |FILME: {salas[3]["filme"]} | HORÁRIO: {salas[3]["horario"]}")
            print("==============================================================")
            sala = int(input("Digite a sala de cinema que deseja consultar: "))
            area_cliente(sala)
        # Encaminha o usuário para a área de administrador.
        elif opcao == 2:
            area_admin()
        # Encerra a repetição e finaliza o programa
        elif opcao == 0:
            print("\nObrigado por acessar nossa bilheteria!")
            print("Até logo!\n")
            break
        # Informa quando o usuário seleciona uma opção não existente.
        else:
            print("Opção inválida!\nTente novamente.")

# ============================================================
# EXECUÇÃO DO PROGRAMA
# ============================================================

# Inicia o programa chamando o menu principal.
menu_principal()
