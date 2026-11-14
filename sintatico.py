# ANALISADOR SINTÁTICO

pos_sintatico = 0
erros_sintaticos = []

# Grupos de operadores e tipos usados pela gramática.
OPERADORES_RELACIONAIS = ("=", "<>", "<", "<=", ">", ">=")
OPERADORES_ADITIVOS = ("+", "-", "OR")
OPERADORES_MULTIPLICATIVOS = ("*", "/", "DIV", "MOD", "AND")
TIPOS_PRIMITIVOS = ("INTEGER", "REAL", "BOOLEAN", "CHAR", "STRING")


def palavra_atual():
    if pos_sintatico >= len(Tabela["palavra"]):
        return None
    return Tabela["palavra"][pos_sintatico]

def classe_atual():
    if pos_sintatico >= len(Tabela["classe"]):
        return None
    return Tabela["classe"][pos_sintatico]

def linha_sintatico():
    if pos_sintatico < len(Tabela["linha"]):
        return Tabela["linha"][pos_sintatico]

    if Tabela["linha"]:
        return Tabela["linha"][-1]
    return 0

def avancar_sintatico():
    global pos_sintatico

    if pos_sintatico < len(Tabela["palavra"]):
        pos_sintatico += 1

def erro_sintatico(mensagem):
    erros_sintaticos.append(f"Linha {linha_sintatico()}: {mensagem}")

def aceita(palavra):
    atual = palavra_atual()

    if atual is not None and atual.upper() == palavra.upper():
        avancar_sintatico()
        return True
    return False

def aceita_uma_das(palavras):
    """Consome o token atual se ele estiver entre as palavras informadas."""
    atual = palavra_atual()

    if atual is not None and atual.upper() in palavras:
        avancar_sintatico()
        return True
    return False


def aceita_classe(classe):
    """Consome o token atual se ele pertencer à classe informada."""
    if classe_atual() == classe:
        avancar_sintatico()
        return True
    return False

def erro_esperado(descricao):
    atual = palavra_atual()

    if atual is None:
        erro_sintatico(f"Esperado {descricao}, mas o programa terminou.")
    else:
        erro_sintatico(f"Esperado {descricao}, encontrado '{atual}'.")

def espera(palavra):
    if aceita(palavra):
        return True

    erro_esperado(f"'{palavra}'")
    return False

def espera_classe(classe):
    if aceita_classe(classe):
        return True

    erro_esperado(f"token da classe '{classe}'")
    return False

def estado_s0_programa():
    if not espera("PROGRAM"):
        return False

    if not aceita_classe("V"):
        erro_sintatico("Esperado nome do programa.")
        return False

    if not espera(";"):
        return False

    return estado_declaracoes()

def estado_declaracoes():
    if aceita("CONST") and not estado_const():
        return False

    if aceita("TYPE") and not estado_type():
        return False

    if aceita("VAR") and not estado_var():
        return False

    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    if not espera("END"):
        return False

    return espera(".")

def estado_const():
    while aceita_classe("V"):
        if not espera("="):
            return False

        if not estado_valor():
            return False

        if not espera(";"):
            return False

    return True

def estado_valor():
    if (aceita_classe("N") or aceita_classe("V")
            or aceita_classe("L")):
        return True

    if aceita("-"):
        if aceita_classe("N"):
            return True

        erro_sintatico("Esperado número depois de '-'.")
        return False

    erro_sintatico(f"Valor inválido '{palavra_atual()}'.")
    return False

def estado_type():
    while aceita_classe("V"):
        if not espera("="):
            return False

        if not estado_tipo():
            return False

        if not espera(";"):
            return False

    return True

def estado_tipo():
    if aceita_classe("V"):
        return True

    if aceita("ARRAY"):
        if not espera("["):
            return False

        if not aceita_classe("N"):
            erro_sintatico("Esperado número no início do ARRAY.")
            return False

        if not espera(".."):
            return False

        if not aceita_classe("N"):
            erro_sintatico("Esperado número no final do ARRAY.")
            return False

        if not espera("]"):
            return False

        if not espera("OF"):
            return False

        return estado_tipo()

    if aceita_uma_das(TIPOS_PRIMITIVOS):
        return True

    erro_sintatico(f"Tipo inválido '{palavra_atual()}'.")
    return False

def estado_var():
    while classe_atual() == "V":
        if not estado_lista_variaveis():
            return False

        if not espera(":"):
            return False

        if not estado_tipo():
            return False

        if not espera(";"):
            return False

    return True

def estado_lista_variaveis():
    if not aceita_classe("V"):
        erro_sintatico("Esperado variável.")
        return False

    while aceita(","):
        if not aceita_classe("V"):
            erro_sintatico("Esperado variável depois de ','.")
            return False

    return True

def eh_inicio_comando():
    atual = palavra_atual()

    if classe_atual() == "V":
        return True

    return atual is not None and atual.upper() in {
        "IF", "WHILE", "FOR", "REPEAT", "BEGIN"
    }

def erro_ponto_virgula_ausente():
    erro_sintatico(
        f"Esperado ';' antes do comando '{palavra_atual()}'."
    )

def lista_comandos():
    if palavra_atual() == "END":
        return True

    if not estado_comando():
        return False

    while True:
        if aceita(";"):
            # O ';' antes de END é opcional em Pascal.
            if palavra_atual() == "END":
                return True

            if not estado_comando():
                return False
            continue

        # Se outro comando começou, faltou o separador entre eles.
        if eh_inicio_comando():
            erro_ponto_virgula_ausente()
            return False

        return True

def estado_comando():
    atual = palavra_atual()

    if atual is None:
        erro_sintatico("Esperado comando, mas o programa terminou.")
        return False

    if classe_atual() == "V":
        return estado_variaveis()

    comandos = {
        "IF": estado_if,
        "WHILE": estado_while,
        "FOR": estado_for,
        "REPEAT": estado_repeat,
        "BEGIN": estado_begin_end,
    }

    funcao_comando = comandos.get(atual.upper())
    if funcao_comando is not None:
        return funcao_comando()

    erro_sintatico(f"Comando inesperado '{atual}'.")
    return False

def estado_variaveis():
    avancar_sintatico()

    if aceita(":="):
        return estado_expressao()

    if aceita("("):
        if palavra_atual() != ")":
            if not estado_expressao():
                return False

            while aceita(","):
                if not estado_expressao():
                    return False

        return espera(")")

    erro_sintatico("Esperado ':=' ou '(' depois da variável.")
    return False

def estado_if():
    if not espera("IF"):
        return False

    if not estado_expressao():
        return False

    if not espera("THEN"):
        return False

    if not estado_comando():
        return False

    if aceita("ELSE"):
        return estado_comando()

    return True

def estado_while():
    if not espera("WHILE"):
        return False

    if not estado_expressao():
        return False

    if not espera("DO"):
        return False

    return estado_comando()

def estado_for():
    if not espera("FOR"):
        return False

    if not aceita_classe("V"):
        erro_sintatico("Esperado variável no FOR.")
        return False

    if not espera(":="):
        return False

    if not estado_expressao():
        return False

    if not aceita_uma_das(("TO", "DOWNTO")):
        erro_sintatico("Esperado 'TO' ou 'DOWNTO' no FOR.")
        return False

    if not estado_expressao():
        return False

    if not espera("DO"):
        return False

    return estado_comando()

def estado_repeat():
    if not espera("REPEAT"):
        return False

    if not estado_comando():
        return False

    while True:
        if aceita(";"):
            # O último comando do REPEAT pode vir seguido diretamente de UNTIL.
            if palavra_atual() == "UNTIL":
                break

            if not estado_comando():
                return False
            continue

        if eh_inicio_comando():
            erro_ponto_virgula_ausente()
            return False

        break

    if not espera("UNTIL"):
        return False

    return estado_expressao()

def estado_begin_end():
    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    return espera("END")

def estado_expressao():
    if not estado_expressao_simples():
        return False

    if palavra_atual() in OPERADORES_RELACIONAIS:
        avancar_sintatico()
        if not estado_expressao_simples():
            return False

    return True

def estado_expressao_simples():
    if palavra_atual() in ("+", "-"):
        avancar_sintatico()

    if not estado_termo():
        return False

    while palavra_atual() in OPERADORES_ADITIVOS:
        avancar_sintatico()
        if not estado_termo():
            return False

    return True

def estado_termo():
    if not estado_fator():
        return False

    while palavra_atual() in OPERADORES_MULTIPLICATIVOS:
        avancar_sintatico()
        if not estado_fator():
            return False

    return True

def estado_fator():
    if (aceita_classe("V") or aceita_classe("N")
            or aceita_classe("L")):
        return True

    if aceita("NIL"):
        return True

    if aceita("NOT"):
        return estado_fator()

    if aceita("("):
        if not estado_expressao():
            return False
        return espera(")")

    erro_sintatico(f"Esperado fator, encontrado '{palavra_atual()}'.")
    return False

def classificador_sintatico(T):
    global pos_sintatico, Tabela

    Tabela = T
    pos_sintatico = 0
    erros_sintaticos.clear()

    if not Tabela["palavra"]:
        print("\nTabela de tokens vazia.")
        return False

    if estado_s0_programa():
        if pos_sintatico == len(Tabela["palavra"]):
            print("\nANÁLISE SINTÁTICA")
            print("Programa sintaticamente válido.")
            return True

        erro_sintatico(f"Token inesperado '{palavra_atual()}'.")

    print("\nANÁLISE SINTÁTICA")
    print("Foram encontrados erros sintáticos:")

    for erro in erros_sintaticos:
        print("-", erro)

    return False

