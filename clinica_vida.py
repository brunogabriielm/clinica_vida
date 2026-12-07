# EXERCÍCIO 01 — Calcular o IMC do paciente

def calcular_imc(peso_kg, altura_m):
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1)


# EXERCÍCIO 02 — Classificar IMC e verificar risco

def classificar_imc(imc, verificar_risco=True):
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25.0:
        classificacao = "Peso normal ✅"
    elif imc < 30.0:
        classificacao = "Sobrepeso ⚠️"
    else:
        classificacao = "Obesidade ❌"

    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado 🚨"
    else:
        alerta = ""

    return classificacao, alerta


# EXERCÍCIO 03 — Emitir a ficha de triagem do paciente

def emitir_ficha(nome, idade, peso, altura):
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)

    print("=" * 36)
    print("   🏥 CLÍNICA VIDA+ — TRIAGEM")
    print("=" * 36)
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"Peso/Alt : {peso} kg / {altura} m")
    print("-" * 36)
    print(f"IMC      : {imc}")

    if alerta:
        print(f"Classificação: {classificacao}  {alerta}")
    else:
        print(f"Classificação: {classificacao}")

    print("=" * 36)


# EXERCÍCIO 04 — Relatório diário da clínica

def calcular_imc_medio(lista_imcs):
    if len(lista_imcs) == 0:
        return 0.0
    media = sum(lista_imcs) / len(lista_imcs)
    return round(media, 1)


def contar_classificacoes(lista_imcs):
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs:
        classificacao, _ = classificar_imc(imc, False)
        if classificacao.startswith("Abaixo do peso"):
            abaixo += 1
        elif classificacao.startswith("Peso normal"):
            normal += 1
        elif classificacao.startswith("Sobrepeso"):
            sobrepeso += 1
        else:
            obesidade += 1

    return abaixo, normal, sobrepeso, obesidade


def relatorio_diario_clinica(nome_unidade, lista_imcs):
    titulo = f"📊 RELATÓRIO — TURNO: {nome_unidade.upper()}"

    print("╔" + "═" * 34 + "╗")
    print(f"║  {titulo:<31}║")
    print("╠" + "═" * 34 + "╣")

    if len(lista_imcs) == 0:
        print("  Nenhum paciente triado ainda.")
    else:
        media = calcular_imc_medio(lista_imcs)
        abaixo, normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

        print(f"  Pacientes triados : {len(lista_imcs)}")
        print(f"  IMC médio         : {media}")
        print("  " + "─" * 31)
        print(f"  Abaixo do peso    : {abaixo}")
        print(f"  Peso normal       : {normal}")
        print(f"  Sobrepeso         : {sobrepeso}")
        print(f"  Obesidade         : {obesidade}")

    print("╚" + "═" * 34 + "╝")


# EXERCÍCIO 05 — Sistema de priorização de atendimento

def verificar_pressao(sistolica, diastolica):
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva 🚨"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão ⚠️"
    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"
    else:
        return "Normal ✅"


def definir_prioridade(classif_imc, classificar_pressao):
    if classificar_pressao.startswith("Crise Hipertensiva"):
        return "URGENTE 🚨"
    elif classif_imc.startswith("Obesidade") or classificar_pressao.startswith("Hipertensão"):
        return "Prioritário ⚠️"
    else:
        return "Normal"


def emitir_ficha_completa(nome, idade, peso, altura, sistolica, diastolica):
    imc = calcular_imc(peso, altura)
    classif_imc, alerta = classificar_imc(imc)
    classificar_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classificar_pressao)

    print("=" * 36)
    print("  🏥 CLÍNICA VIDA+ — FICHA COMPLETA")
    print("=" * 36)
    print(f"Paciente   : {nome}")
    print(f"Idade      : {idade} anos")
    print(f"IMC        : {imc} — {classif_imc}")
    if alerta:
        print(f"Alerta IMC : {alerta}")
    print(f"Pressão    : {sistolica}/{diastolica} mmHg — {classificar_pressao}")
    print("-" * 36)
    print(f"PRIORIDADE : {prioridade}")
    print("=" * 36)


# LEITURA DOS DADOS — o usuário digita os valores no terminal

def ler_numero(mensagem):
    # Aceita vírgula ou ponto (1,75 ou 1.75)
    texto = input(mensagem).replace(",", ".")
    return float(texto)


def ler_inteiro(mensagem):
    return int(input(mensagem))


# MENU PRINCIPAL

while True:
    print("\n========= CLÍNICA VIDA+ =========")
    print("1 - Calcular IMC")
    print("2 - Classificar um IMC")
    print("3 - Emitir ficha de triagem")
    print("4 - Relatório do turno")
    print("5 - Ficha completa (IMC + pressão)")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        peso = ler_numero("Peso (kg): ")
        altura = ler_numero("Altura (m): ")
        imc = calcular_imc(peso, altura)
        if imc == -1.0:
            print("Dados inválidos!")
        else:
            print(f"IMC: {imc}")

    elif opcao == "2":
        imc = ler_numero("Digite o IMC: ")
        classificacao, alerta = classificar_imc(imc)
        print(f"{classificacao} {alerta}")

    elif opcao == "3":
        nome = input("Nome do paciente: ")
        idade = ler_inteiro("Idade: ")
        peso = ler_numero("Peso (kg): ")
        altura = ler_numero("Altura (m): ")
        emitir_ficha(nome, idade, peso, altura)

    elif opcao == "4":
        turno = input("Nome do turno (ex: Manhã): ")
        lista_imcs = []
        print("Digite os IMCs um por vez. Aperte Enter vazio para terminar.")
        while True:
            texto = input(f"IMC do paciente {len(lista_imcs) + 1}: ")
            if texto == "":
                break
            lista_imcs.append(float(texto.replace(",", ".")))
        relatorio_diario_clinica(turno, lista_imcs)

    elif opcao == "5":
        nome = input("Nome do paciente: ")
        idade = ler_inteiro("Idade: ")
        peso = ler_numero("Peso (kg): ")
        altura = ler_numero("Altura (m): ")
        sistolica = ler_inteiro("Pressão sistólica (a maior, ex: 120): ")
        diastolica = ler_inteiro("Pressão diastólica (a menor, ex: 80): ")
        emitir_ficha_completa(nome, idade, peso, altura, sistolica, diastolica)

    elif opcao == "0":
        print("Até logo!")
        break

    else:
        print("Opção inválida, tente de novo.")
