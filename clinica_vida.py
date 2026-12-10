# EXERCÍCIO 01 — Calcular o IMC do paciente

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1)


# EXERCÍCIO 02 — Classificar IMC e verificar risco

def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple:
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25.0:
        classificacao = "Peso normal"
    elif imc < 30.0:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado"
    else:
        alerta = ""

    return classificacao, alerta


# EXERCÍCIO 03 — Emitir a ficha de triagem do paciente

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)

    print("=" * 36)
    print("   CLÍNICA VIDA+ — TRIAGEM")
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

def calcular_imc_medio(lista_imcs: list) -> float:
    if len(lista_imcs) == 0:
        return 0.0
    media = sum(lista_imcs) / len(lista_imcs)
    return round(media, 1)


def contar_classificacoes(lista_imcs: list) -> tuple:
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs:
        classificacao, _ = classificar_imc(imc, verificar_risco=False)
        if classificacao.startswith("Abaixo do peso"):
            abaixo += 1
        elif classificacao.startswith("Peso normal"):
            normal += 1
        elif classificacao.startswith("Sobrepeso"):
            sobrepeso += 1
        else:
            obesidade += 1

    return abaixo, normal, sobrepeso, obesidade


def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list) -> None:
    titulo = f"RELATÓRIO — TURNO: {nome_unidade.upper()}"

    print("╔" + "═" * 34 + "╗")
    print(f"║  {titulo:<32}║")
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

def verificar_pressao(sistolica: int, diastolica: int) -> str:
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão"
    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"
    else:
        return "Normal"


def definir_prioridade(classif_imc: str, classificar_pressao: str) -> str:
    if classificar_pressao.startswith("Crise Hipertensiva"):
        return "URGENTE"
    elif classif_imc.startswith("Obesidade") or classificar_pressao.startswith("Hipertensão"):
        return "Prioritário"
    else:
        return "Normal"


def emitir_ficha_completa(nome: str, idade: int, peso: float, altura: float,
                          sistolica: int, diastolica: int) -> None:
    imc = calcular_imc(peso, altura)
    classif_imc, alerta = classificar_imc(imc)
    classificar_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classificar_pressao)

    print("=" * 36)
    print("  CLÍNICA VIDA+ — FICHA COMPLETA")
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


if __name__ == "__main__":
    print("\n----- EXERCÍCIO 01 -----\n")
    imc = calcular_imc(70, 1.75)
    print(f"IMC: {imc}")

    imc2 = calcular_imc(95, 1.70)
    print(f"IMC: {imc2}")

    invalido = calcular_imc(-5, 1.70)
    print(f"IMC: {invalido}")

    print("\n----- EXERCÍCIO 02 -----\n")
    classif, alerta = classificar_imc(22.9)
    print(f"{classif} {alerta}")

    classif2, alerta2 = classificar_imc(32.9)
    print(f"{classif2} {alerta2}")

    classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
    print(f"{classif3} {alerta3}")

    print("\n----- EXERCÍCIO 03 -----\n")
    emitir_ficha("Maria Souza", 34, 70, 1.75)
    print()
    emitir_ficha("João Pedro", 45, 95, 1.70)

    print("\n----- EXERCÍCIO 04 -----\n")
    imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
    relatorio_diario_clinica("Manhã", imcs_manha)

    print()

    relatorio_diario_clinica("Tarde", [])

    print("\n----- EXERCÍCIO 05 -----\n")
    emitir_ficha_completa(
        nome="Carlos Andrade",
        idade=58,
        peso=95,
        altura=1.70,
        sistolica=185,
        diastolica=110
    )
    print()
    emitir_ficha_completa(
        nome="Beatriz Lima",
        idade=29,
        peso=60,
        altura=1.65,
        sistolica=118,
        diastolica=76
    )
