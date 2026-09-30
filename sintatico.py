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

        if aceita("INTEGER") or aceita("REAL") or aceita("BOOLEAN") or aceita("CHAR") or aceita("STRING"):
                return True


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

def classificador_sintatico(T):
    global pos_sintatico
    global Tabela
    Tabela = T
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
