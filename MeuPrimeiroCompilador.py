transicoes = {
        ("S0", "A"): "S1",
        ("S0", "B"): "S8",
        ("S0", "C"): "S13",
        ("S0", "D"): "S21",
        ("S0", "E"): "S29",
        ("S0", "F"): "S35",
        ("S0", "G"): "S48",
        ("S0", "I"): "S52",
        ("S0", "L"): "S55",
        ("S0", "M"): "S60",
        ("S0", "N"): "S63",
        ("S0", "O"): "S68",
        ("S0", "P"): "S71",
        ("S0", "R"): "S89",
        ("S0", "S"): "S99",
        ("S0", "T"): "S102",
        ("S0", "U"): "S110",
        ("S0", "V"): "S115",
        ("S0", "W"): "S118",

        # =========================
        # A
        # =========================

        # AND
        ("S1", "N"): "S2",
        ("S2", "D"): "S3",

        # ARRAY
        ("S1", "R"): "S4",
        ("S4", "R"): "S5",
        ("S5", "A"): "S6",
        ("S6", "Y"): "S7",


        # =========================
        # BEGIN
        # =========================

        ("S8", "E"): "S9",
        ("S9", "G"): "S10",
        ("S10", "I"): "S11",
        ("S11", "N"): "S12",


        # =========================
        # CASE / CONST
        # =========================

        # CASE
        ("S13", "A"): "S14",
        ("S14", "S"): "S15",
        ("S15", "E"): "S16",

        # CONST
        ("S13", "O"): "S17",
        ("S17", "N"): "S18",
        ("S18", "S"): "S19",
        ("S19", "T"): "S20",


        # =========================
        # DIV / DO / DOWNTO
        # =========================

        # DIV
        ("S21", "I"): "S22",
        ("S22", "V"): "S23",

        # DO
        ("S21", "O"): "S24",

        # DOWNTO
        ("S24", "W"): "S25",
        ("S25", "N"): "S26",
        ("S26", "T"): "S27",
        ("S27", "O"): "S28",


        # =========================
        # ELSE / END
        # =========================

        # ELSE
        ("S29", "L"): "S30",
        ("S30", "S"): "S31",
        ("S31", "E"): "S32",

        # END
        ("S29", "N"): "S33",
        ("S33", "D"): "S34",


        # =========================
        # FILE / FOR / FUNCTION
        # =========================

        # FILE
        ("S35", "I"): "S36",
        ("S36", "L"): "S37",
        ("S37", "E"): "S38",

        # FOR
        ("S35", "O"): "S39",
        ("S39", "R"): "S40",

        # FUNCTION
        ("S35", "U"): "S41",
        ("S41", "N"): "S42",
        ("S42", "C"): "S43",
        ("S43", "T"): "S44",
        ("S44", "I"): "S45",
        ("S45", "O"): "S46",
        ("S46", "N"): "S47",


        # =========================
        # GOTO
        # =========================

        ("S48", "O"): "S49",
        ("S49", "T"): "S50",
        ("S50", "O"): "S51",


        # =========================
        # IF / IN
        # =========================

        # IF
        ("S52", "F"): "S53",

        # IN
        ("S52", "N"): "S54",


        # =========================
        # LABEL
        # =========================

        ("S55", "A"): "S56",
        ("S56", "B"): "S57",
        ("S57", "E"): "S58",
        ("S58", "L"): "S59",


        # =========================
        # MOD
        # =========================

        ("S60", "O"): "S61",
        ("S61", "D"): "S62",


        # =========================
        # NIL / NOT
        # =========================

        # NIL
        ("S63", "I"): "S64",
        ("S64", "L"): "S65",

        # NOT
        ("S63", "O"): "S66",
        ("S66", "T"): "S67",


        # =========================
        # OF / OR
        # =========================

        # OF
        ("S68", "F"): "S69",

        # OR
        ("S68", "R"): "S70",


        # =========================
        # PACKED / PROCEDURE / PROGRAM
        # =========================

        # P
        ("S71", "A"): "S72",
        ("S71", "R"): "S77",

        # PACKED
        ("S72", "C"): "S73",
        ("S73", "K"): "S74",
        ("S74", "E"): "S75",
        ("S75", "D"): "S76",

        # PROCEDURE
        ("S77", "O"): "S78",
        ("S78", "C"): "S79",
        ("S79", "E"): "S80",
        ("S80", "D"): "S81",
        ("S81", "U"): "S82",
        ("S82", "R"): "S83",
        ("S83", "E"): "S84",

        # PROGRAM
        ("S78", "G"): "S85",
        ("S85", "R"): "S86",
        ("S86", "A"): "S87",
        ("S87", "M"): "S88",


        # =========================
        # RECORD / REPEAT
        # =========================

        # R
        ("S89", "E"): "S90",

        # RECORD
        ("S90", "C"): "S91",
        ("S91", "O"): "S92",
        ("S92", "R"): "S93",
        ("S93", "D"): "S94",

        # REPEAT
        ("S90", "P"): "S95",
        ("S95", "E"): "S96",
        ("S96", "A"): "S97",
        ("S97", "T"): "S98",


        # =========================
        # SET
        # =========================

        ("S99", "E"): "S100",
        ("S100", "T"): "S101",


        # =========================
        # THEN / TO / TYPE
        # =========================

        # T
        ("S102", "H"): "S103",
        ("S102", "O"): "S106",
        ("S102", "Y"): "S107",

        # THEN
        ("S103", "E"): "S104",
        ("S104", "N"): "S105",

        # TO
        # S106 já é final

        # TYPE
        ("S107", "P"): "S108",
        ("S108", "E"): "S109",


        # =========================
        # UNTIL
        # =========================

        ("S110", "N"): "S111",
        ("S111", "T"): "S112",
        ("S112", "I"): "S113",
        ("S113", "L"): "S114",


        # =========================
        # VAR
        # =========================

        ("S115", "A"): "S116",
        ("S116", "R"): "S117",


        # =========================
        # WHILE / WITH
        # =========================

        # W
        ("S118", "H"): "S119",
        ("S118", "I"): "S123",

        # WHILE
        ("S119", "I"): "S120",
        ("S120", "L"): "S121",
        ("S121", "E"): "S122",

        # WITH
        ("S123", "T"): "S124",
        ("S124", "H"): "S125",
        
        # ==========================================
        # PONTUAÇÃO
        # ==========================================

        # ,
        ("S0", ","): "S126",

        # ;
        ("S0", ";"): "S127",

        # :
        ("S0", ":"): "S128",

        # := 
        ("S128", "="): "S129",

        # ^
        ("S0", "^"): "S130",

        # (
        ("S0", "("): "S131",

        # )
        ("S0", ")"): "S132",

        # .
        ("S0", "."): "S133",

        # ..
        ("S133", "."): "S134",

        # [
        ("S0", "["): "S135",

        # ]
        ("S0", "]"): "S136",

        # {
        ("S0", "{"): "S137",

        # }
        ("S0", "}"): "S138",


        # ==========================================
        # OPERADORES ARITMÉTICOS
        # ==========================================

        # +
        ("S0", "+"): "S139",

        # -
        ("S0", "-"): "S140",

        # *
        ("S0", "*"): "S141",

        # /
        ("S0", "/"): "S142",


        # ==========================================
        # OPERADORES RELACIONAIS
        # ==========================================

        # =
        ("S0", "="): "S143",

        # >
        ("S0", ">"): "S144",

        # >=
        ("S144", "="): "S145",

        # <
        ("S0", "<"): "S146",

        # <=
        ("S146", "="): "S147",

        # <>
        ("S146", ">"): "S148",
}

estados_finais = {
        # =========================
        # PALAVRAS RESERVADAS
        # =========================

        "S3": "AND",
        "S7": "ARRAY",
        "S12": "BEGIN",
        "S16": "CASE",
        "S20": "CONST",
        "S23": "DIV",
        "S24": "DO",
        "S28": "DOWNTO",
        "S32": "ELSE",
        "S34": "END",
        "S38": "FILE",
        "S40": "FOR",
        "S47": "FUNCTION",
        "S51": "GOTO",
        "S53": "IF",
        "S54": "IN",
        "S59": "LABEL",
        "S62": "MOD",
        "S65": "NIL",
        "S67": "NOT",
        "S69": "OF",
        "S70": "OR",
        "S76": "PACKED",
        "S84": "PROCEDURE",
        "S88": "PROGRAM",
        "S94": "RECORD",
        "S98": "REPEAT",
        "S101": "SET",
        "S105": "THEN",
        "S106": "TO",
        "S109": "TYPE",
        "S114": "UNTIL",
        "S117": "VAR",
        "S122": "WHILE",
        "S125": "WITH",


        # =========================
        # PONTUAÇÃO
        # =========================

        "S126": ",",
        "S127": ";",
        "S128": ":",

        # atribuição
        "S129": ":=",

        "S130": "^",
        "S131": "(",
        "S132": ")",

        # ponto
        "S133": ".",

        # intervalo
        "S134": "..",

        "S135": "[",
        "S136": "]",
        "S137": "{",
        "S138": "}",


        # =========================
        # ARITMÉTICOS
        # =========================

        "S139": "+",
        "S140": "-",
        "S141": "*",
        "S142": "/",


        # =========================
        # RELACIONAIS
        # =========================

        "S143": "=",
        "S144": ">",
        "S145": ">=",
        "S146": "<",
        "S147": "<=",
        "S148": "<>",
}

Tabela = {
    'palavra': [],
    'linha': [],
    'classe': [],
}


def adicionar_tabela(palavra, linha, classe):

    Tabela['palavra'].append(palavra)

    Tabela['linha'].append(linha)

    Tabela['classe'].append(classe)


def classificar_palavra(palavra):

    # STRING
    if len(palavra) >= 2 and palavra[0] == "'" and palavra[-1] == "'":
        return 'L'

    # PONTUAÇÃO
    if palavra in [',', ';', ':', '(', ')', '.', '..', '[', ']', '{', '}']:
        return 'P'

    # ATRIBUIÇÃO
    if palavra == ':=':
        return 'A'

    # SÍMBOLOS
    if palavra in ['^', '+', '-', '*', '/', '=', '>', '>=', '<', '<=', '<>']:
        return 'S'

    retorno = 'V'

    # NÚMERO
    if palavra[0] in '0123456789':

        retorno = 'N'

        for caractere in palavra:

            if caractere not in '0123456789':

                retorno = 'E'

                break

    else:

        estado = 'S0'
        reconheceu_toda_palavra = True

        for caractere in palavra.upper():

            if (estado, caractere) in transicoes:

                estado = transicoes[(estado, caractere)]

            else:

                reconheceu_toda_palavra = False
                # Verifica se pode ser uma variável
                for letra in palavra:

                    if letra.upper() not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789':

                        retorno = 'E'

                        break

                break

        # Verifica se chegou em uma palavra reservada
        if reconheceu_toda_palavra and estado in estados_finais:
            retorno = 'R'

    return retorno


def separar_tokens(linha, comentario):

    tokens = []

    palavra = ""

    i = 0

    while i < len(linha):

        caractere = linha[i]


        # ==================================================
        # ESTAMOS DENTRO DE UM COMENTÁRIO
        # ==================================================

        if comentario:

            # Comentário do tipo { ... }

            if caractere == '}':

                comentario = False

            # Comentário do tipo (* ... *)

            elif caractere == '*' and i + 1 < len(linha) and linha[i + 1] == ')':

                comentario = False

                i += 1

            i += 1

            continue


        # ==================================================
        # STRING
        # ==================================================

        if caractere == "'":

            # Se já existe uma palavra antes da string
            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            palavra = "'"

            i += 1

            # Lê tudo até encontrar a próxima aspas simples
            while i < len(linha):

                palavra += linha[i]

                if linha[i] == "'":

                    break

                i += 1

            # Se chegou no final sem encontrar '
            if palavra[-1] != "'":

                tokens.append(palavra)

            else:

                tokens.append(palavra)

            palavra = ""

            i += 1

            continue


        # ==================================================
        # INÍCIO DE COMENTÁRIO
        # ==================================================

        # Comentário { ... }

        if caractere == '{':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            comentario = True

            i += 1

            continue


        # Comentário (* ... *)

        if caractere == '(' and i + 1 < len(linha) and linha[i + 1] == '*':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            comentario = True

            i += 2

            continue


        # ==================================================
        # COMENTÁRIO DE UMA LINHA
        # ==================================================

        if caractere == '/' and i + 1 < len(linha) and linha[i + 1] == '/':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            # Tudo que vier depois será ignorado
            break


        # ==================================================
        # ESPAÇO, TAB OU QUEBRA DE LINHA
        # ==================================================

        if caractere == ' ' or caractere == '\t' or caractere == '\n':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            i += 1

            continue


        # ==================================================
        # SÍMBOLOS COM DOIS CARACTERES
        # ==================================================

        # :=

        if caractere == ':':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            if i + 1 < len(linha) and linha[i + 1] == '=':

                tokens.append(':=')

                i += 2

                continue

            else:

                tokens.append(':')

                i += 1

                continue


        # <= ou <>

        if caractere == '<':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            if i + 1 < len(linha):

                if linha[i + 1] == '=':

                    tokens.append('<=')

                    i += 2

                    continue

                elif linha[i + 1] == '>': 

                    tokens.append('<>')

                    i += 2

                    continue

            tokens.append('<')

            i += 1

            continue


        # >=

        if caractere == '>':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            if i + 1 < len(linha) and linha[i + 1] == '=':

                tokens.append('>=')

                i += 2

                continue

            else:

                tokens.append('>')

                i += 1

                continue


        # ..

        if caractere == '.':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            if i + 1 < len(linha) and linha[i + 1] == '.':

                tokens.append('..')

                i += 2

                continue

            else:

                tokens.append('.')

                i += 1

                continue


        # ==================================================
        # SÍMBOLOS DE UM CARACTERE
        # ==================================================

        if caractere in ',;^()[]{}+-*/=':

            if palavra != "":

                tokens.append(palavra)

                palavra = ""

            tokens.append(caractere)

            i += 1

            continue


        # ==================================================
        # LETRAS / NÚMEROS
        # ==================================================

        palavra += caractere

        i += 1


    # Se terminou a linha e ainda existe uma palavra

    if palavra != "":

        tokens.append(palavra)


    return tokens, comentario


def classificador_lexico(programa):

    if programa is None:

        return -1

    cont = 1

    comentario = False

    for linha in programa.readlines():

        # NÃO usamos upper() aqui!
        # Assim strings como 'Henrique' continuam iguais.

        tokens, comentario = separar_tokens(linha, comentario)

        for palavra in tokens:

            classe = classificar_palavra(palavra)

            if (classe != 'L'):
                palavra = palavra.upper()

            adicionar_tabela(palavra, cont, classe)

        cont += 1


    # Se chegou ao final do arquivo ainda dentro de comentário
    if comentario:

        adicionar_tabela('COMENTARIO NAO FECHADO', cont - 1, 'E')


def imprimir_tabela():

    cabecalho = ('Palavra', 'Linha', 'Classe')

    print(
        f'{"%-28s" % cabecalho[0]} '
        f'{"%-8s" % cabecalho[1]} '
        f'{"%5s" % cabecalho[2]}'
    )

    for i in range(len(Tabela['palavra'])):

        print(
            f'{"%-30s" % Tabela["palavra"][i]} '
            f'{"%-5s" % Tabela["linha"][i]} '
            f'{"%5s" % Tabela["classe"][i]}'
        )




# ANALISADOR SINTÁTICO:

pos_sintatico = 0
erros_sintaticos = []

def palavra_atual():
    if pos_sintatico >= len(Tabela["palavra"]):
        return None

    return Tabela["palavra"][pos_sintatico]

def classe_atual():
    if pos_sintatico >= len(Tabela["classe"]):
        return None

    return Tabela["classe"][pos_sintatico]

def linha_sintatico():
    if pos_sintatico >= len(Tabela["linha"]):
        if len(Tabela["linha"]) == 0:
            return 0

        return Tabela["linha"][-1]

    return Tabela["linha"][pos_sintatico]

def avancar_sintatico():
    global pos_sintatico

    if pos_sintatico < len(Tabela["palavra"]):
        pos_sintatico += 1

def erro_sintatico(mensagem):
    erros_sintaticos.append(
        f"Linha {linha_sintatico()}: {mensagem}"
    )

def aceita(palavra):
    atual = palavra_atual()

    if atual is not None:

        if atual.upper() == palavra.upper():

            avancar_sintatico()

            return True

    return False

def espera(palavra):
    if aceita(palavra):
        return True

    atual = palavra_atual()

    if atual is None:
        erro_sintatico(f"Esperado '{palavra}', mas o programa terminou.")

    else:
        erro_sintatico(f"Esperado '{palavra}', encontrado '{atual}'.")

    return False

def espera_classe(classe):
    if classe_atual() == classe:
        avancar_sintatico()
        return True

    atual = palavra_atual()

    if atual is None:
        erro_sintatico(f"Esperado token da classe '{classe}', "f"mas o programa terminou.")

    else:
        erro_sintatico(f"Esperado token da classe '{classe}', "f"encontrado '{atual}'.")

    return False

def estado_s0_programa():

    # PROGRAM

    if not espera("PROGRAM"):
        return False


    # "VARIÁVEL" - nome do programa

    if classe_atual() != "V":
        erro_sintatico("Esperado nome do programa.")

        return False

    avancar_sintatico()


    # ;

    if not espera(";"):
        return False


    # Vai para as declarações

    return estado_declaracoes()

def estado_declaracoes():
    if aceita("CONST"):
        if not estado_const():
            return False

    if aceita("TYPE"):
        if not estado_type():
            return False

    if aceita("VAR"):
        if not estado_var():
            return False

    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    if not espera("END"):
        return False

    if not espera("."):
        return False


    return True

def estado_const():
    while classe_atual() == "V":
        # variável
        avancar_sintatico()
        # =
        if not espera("="):
            return False
        # valor
        if not estado_valor():
            return False


        # ;
        if not espera(";"):
            return False


    return True

def estado_valor():

    # número

    if classe_atual() == "N":

        avancar_sintatico()

        return True


    # variável

    if classe_atual() == "V":

        avancar_sintatico()

        return True


    # string / literal

    if classe_atual() == "L":

        avancar_sintatico()

        return True


    # número negativo

    if aceita("-"):

        if classe_atual() == "N":

            avancar_sintatico()

            return True

        erro_sintatico("Esperado número depois de '-'.")

        return False


    erro_sintatico(f"Valor inválido '{palavra_atual()}'.")

    return False

def estado_type():

    while classe_atual() == "V":

        # nome do tipo
        avancar_sintatico()


        # =
        if not espera("="):
            return False


        # TIPO
        if not estado_tipo():
            return False


        # ;
        if not espera(";"):
            return False


    return True

def estado_tipo():

    if classe_atual() == "V":

        avancar_sintatico()

        return True

    if aceita("ARRAY"):

        if not espera("["):
            return False


        if classe_atual() != "N":
            erro_sintatico("Esperado número no início do ARRAY.")
            return False

        avancar_sintatico()

        if not espera(".."):
            return False


        if classe_atual() != "N":
            erro_sintatico("Esperado número no final do ARRAY.")
            return False

        avancar_sintatico()


        if not espera("]"):
            return False


        if not espera("OF"):
            return False


        return estado_tipo()


    erro_sintatico(f"Tipo inválido '{palavra_atual()}'.")

    return False

def estado_var():

    while classe_atual() == "V":

        # "VARIÁVEL"
        if not estado_lista_variaveis():
            return False


        # :
        if not espera(":"):
            return False


        # TIPO
        if not estado_tipo():
            return False


        # ;
        if not espera(";"):
            return False


    return True

def estado_lista_variaveis():
    if classe_atual() != "V":

        erro_sintatico("Esperado variável.")

        return False


    avancar_sintatico()


    while aceita(","):
        if classe_atual() != "V":
            erro_sintatico("Esperado variável depois de ','.")
            return False

        avancar_sintatico()


    return True

def lista_comandos():

    if palavra_atual() == "END":
        return True


    if not estado_comando():
        return False


    while aceita(";"):
        if palavra_atual() == "END":
            break

        if not estado_comando():
            return False

    return True

def estado_comando():
    atual = palavra_atual()

    if atual is None:
        erro_sintatico("Esperado comando, mas o programa terminou.")
        return False

    if classe_atual() == "V":
        return estado_variaveis()

    if atual.upper() == "IF":
        return estado_if()

    if atual.upper() == "WHILE":
        return estado_while()

    if atual.upper() == "FOR":
        return estado_for()

    if atual.upper() == "REPEAT":
        return estado_repeat()

    if atual.upper() == "BEGIN":
        return estado_begin_end()

    erro_sintatico(f"Comando inesperado '{atual}'.")

    return False

def estado_variaveis():
    avancar_sintatico()

    if espera(":="):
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
    return True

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
        if not estado_comando():
            return False

    return True

def estado_while():
    if not espera("WHILE"):
        return False

    if not estado_expressao():
        return False

    if not espera("DO"):
        return False

    if not estado_comando():
        return False

    return True

def estado_for():
    if not espera("FOR"):
        return False

    if classe_atual() != "V":
        erro_sintatico("Esperado variável no FOR.")
        return False

    avancar_sintatico()

    if not espera(":="):
        return False

    if not estado_expressao():
        return False

    if not aceita("TO") and not aceita("DOWNTO"):
        erro_sintatico("Esperado 'TO' ou 'DOWNTO' no FOR.")
        return False

    if not estado_expressao():
        return False

    if not espera("DO"):
        return False

    if not estado_comando():
        return False

    return True

def estado_repeat():
    if not espera("REPEAT"):
        return False

    if not estado_comando():
        return False

    while aceita(";"):
        if palavra_atual() == "UNTIL":
            break

        if not estado_comando():
            return False

    if not espera("UNTIL"):
        return False

    if not estado_expressao():
        return False

    return True

def estado_begin_end():
    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    if not espera("END"):
        return False


    return True

def estado_expressao():
    if not estado_expressao_simples():
        return False

    if palavra_atual() in ["=", "<>", "<", "<=", ">", ">="]:
        avancar_sintatico()

        if not estado_expressao_simples():
            return False


    return True

def estado_expressao_simples():
    if palavra_atual() in ["+", "-"]:
        avancar_sintatico()

    if not estado_termo():
        return False

    while palavra_atual() in ["+","-","OR"]:
        avancar_sintatico()

        if not estado_termo():
            return False


    return True

def estado_termo():
    if not estado_fator():
        return False

    while palavra_atual() in ["*","/","DIV","MOD","AND"]:
        avancar_sintatico()

        if not estado_fator():
            return False

    return True

def estado_fator():
    if classe_atual() == "V":
        avancar_sintatico()
        return True

    if classe_atual() == "N":
        avancar_sintatico()
        return True

    if classe_atual() == "L":
        avancar_sintatico()
        return True

    if aceita("NIL"):
        return True

    if aceita("NOT"):
        return estado_fator()

    if aceita("("):
        if not estado_expressao():
            return False

        if not espera(")"):
            return False

        return True


    erro_sintatico(f"Esperado fator, encontrado '{palavra_atual()}'.")

    return False

def classificador_sintatico():
    global pos_sintatico
    pos_sintatico = 0
    erros_sintaticos.clear()


    if len(Tabela["palavra"]) == 0:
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

programa = open('programa.txt', 'r')

classificador_lexico(programa)

programa.close()

imprimir_tabela()

classificador_sintatico()