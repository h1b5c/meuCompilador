# ANALISADOR SINTÁTICO

from copy import deepcopy

pos_sintatico = 0
erros_sintaticos = []

# Informações recolhidas durante a análise para futura utilização
# pelo analisador semântico.
informacoes_semanticas = {
    "variaveis_globais": [],
    "constantes": [],
    "tipos": [],
    "funcoes": [],
}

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

    # Uma seção pode conter várias declarações FUNCTION.
    while aceita("FUNCTION"):
        if not estado_funcao():
            return False

    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    if not espera("END"):
        return False

    return espera(".")

def estado_const(destino=None):
    """Analisa constantes e registra seus nomes e tipos para o semântico."""
    while classe_atual() == "V":
        nome = palavra_atual().upper()
        linha = linha_sintatico()
        avancar_sintatico()

        if not espera("="):
            return False

        inicio_valor = pos_sintatico
        if not estado_valor():
            return False
        fim_valor = pos_sintatico

        palavras = Tabela["palavra"][inicio_valor:fim_valor]
        classes = Tabela["classe"][inicio_valor:fim_valor]
        valor = " ".join(palavras)
        tipo = None

        if palavras:
            primeiro = palavras[0]
            if classes[0] == "N":
                tipo = "REAL" if "." in primeiro else "INTEGER"
            elif classes[0] == "L":
                conteudo = primeiro[1:-1]
                tipo = "CHAR" if len(conteudo) == 1 else "STRING"
            elif primeiro.upper() in ("TRUE", "FALSE"):
                tipo = "BOOLEAN"

        if not espera(";"):
            return False

        simbolo = {
            "nome": nome,
            "tipo": tipo,
            "valor": valor,
            "linha": linha,
        }
        destino_lista = (informacoes_semanticas["constantes"]
                         if destino is None else destino["constantes"])
        destino_lista.append(simbolo)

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


def estado_type(destino=None):
    """Analisa aliases de tipos e os disponibiliza ao analisador semântico."""
    while classe_atual() == "V":
        nome = palavra_atual().upper()
        linha = linha_sintatico()
        avancar_sintatico()

        if not espera("="):
            return False

        tipo_base = ler_tipo()
        if tipo_base is None:
            return False

        if not espera(";"):
            return False

        simbolo = {
            "nome": nome,
            "tipo": tipo_base,
            "linha": linha,
        }
        destino_lista = (informacoes_semanticas["tipos"]
                         if destino is None else destino["tipos"])
        destino_lista.append(simbolo)

    return True


def ler_tipo():
    """Consome um tipo e devolve sua representação textual.

    Exemplos: INTEGER, REAL, MEU_TIPO ou ARRAY[1..10] OF INTEGER.
    Devolve None quando encontra um tipo inválido.
    """
    atual = palavra_atual()

    if classe_atual() == "V":
        avancar_sintatico()
        return atual.upper()

    if aceita("ARRAY"):
        if not espera("["):
            return None

        if not aceita_classe("N"):
            erro_sintatico("Esperado número no início do ARRAY.")
            return None
        inicio = Tabela["palavra"][pos_sintatico - 1]

        if not espera(".."):
            return None

        if not aceita_classe("N"):
            erro_sintatico("Esperado número no final do ARRAY.")
            return None
        fim = Tabela["palavra"][pos_sintatico - 1]

        if not espera("]") or not espera("OF"):
            return None

        tipo_elemento = ler_tipo()
        if tipo_elemento is None:
            return None

        return f"ARRAY[{inicio}..{fim}] OF {tipo_elemento}"

    if aceita_uma_das(TIPOS_PRIMITIVOS):
        return atual.upper()

    erro_sintatico(f"Tipo inválido '{palavra_atual()}'.")
    return None


def estado_tipo():
    """Mantém a interface booleana usada pelas regras existentes."""
    return ler_tipo() is not None

def estado_var(destino=None):
    """Analisa declarações VAR.

    Sem destino, registra as variáveis no nível global.
    Quando destino é o dicionário de uma função, registra variáveis locais.
    """
    while classe_atual() == "V":
        declaracoes = estado_lista_variaveis()
        if declaracoes is None:
            return False

        if not espera(":"):
            return False

        tipo = ler_tipo()
        if tipo is None:
            return False

        if not espera(";"):
            return False

        for nome, linha in declaracoes:
            simbolo = {
                "nome": nome,
                "tipo": tipo,
                "linha": linha,
            }
            if destino is None:
                informacoes_semanticas["variaveis_globais"].append(simbolo)
            else:
                destino["variaveis_locais"].append(simbolo)

    return True


def estado_lista_variaveis():
    """Lê uma lista como A, B, C e devolve (nome, linha) de cada item."""
    if classe_atual() != "V":
        erro_sintatico("Esperado variável.")
        return None

    declaracoes = []
    declaracoes.append((palavra_atual().upper(), linha_sintatico()))
    avancar_sintatico()

    while aceita(","):
        if classe_atual() != "V":
            erro_sintatico("Esperado variável depois de ','.")
            return None

        declaracoes.append((palavra_atual().upper(), linha_sintatico()))
        avancar_sintatico()

    return declaracoes


def estado_parametros_formais():
    """Analisa parâmetros formais separados por ';'.

    Cada seção aceita, por exemplo, N: INTEGER ou VAR K: INTEGER.
    Também aceita listas de nomes: A, B: INTEGER.
    """
    parametros = []

    if palavra_atual() == ")":
        return parametros

    while True:
        modo = "REFERENCIA" if aceita("VAR") else "VALOR"

        nomes = estado_lista_variaveis()
        if nomes is None:
            return None

        if not espera(":"):
            return None

        tipo = ler_tipo()
        if tipo is None:
            return None

        for nome, linha in nomes:
            parametros.append({
                "nome": nome,
                "tipo": tipo,
                "modo": modo,
                "linha": linha,
            })

        if not aceita(";"):
            break

        if palavra_atual() == ")":
            erro_sintatico("Esperado parâmetro depois de ';'.")
            return None

    return parametros


def estado_declaracoes_funcao(funcao):
    """Analisa declarações locais e o bloco de uma função."""
    if aceita("CONST") and not estado_const(destino=funcao):
        return False

    if aceita("TYPE") and not estado_type(destino=funcao):
        return False

    if aceita("VAR") and not estado_var(destino=funcao):
        return False

    if not espera("BEGIN"):
        return False

    if not lista_comandos():
        return False

    if not espera("END"):
        return False

    # Em Pascal, a declaração da função termina com ';' após o END.
    return espera(";")


def estado_funcao():
    """Analisa a declaração de uma função Pascal e registra sua assinatura."""
    if classe_atual() != "V":
        erro_sintatico("Esperado nome da função.")
        return False

    nome = palavra_atual().upper()
    linha_funcao = linha_sintatico()
    avancar_sintatico()

    parametros = []
    if aceita("("):
        parametros = estado_parametros_formais()
        if parametros is None:
            return False
        if not espera(")"):
            return False

    if not espera(":"):
        return False

    tipo_retorno = ler_tipo()
    if tipo_retorno is None:
        return False

    if not espera(";"):
        return False

    funcao = {
        "nome": nome,
        "tipo_retorno": tipo_retorno,
        "linha": linha_funcao,
        "parametros": parametros,
        "variaveis_locais": [],
        "constantes": [],
        "tipos": [],
    }
    informacoes_semanticas["funcoes"].append(funcao)

    return estado_declaracoes_funcao(funcao)

def eh_inicio_comando():
    """Verifica se o token atual pode iniciar um comando Pascal."""
    atual = palavra_atual()

    if classe_atual() == "V":
        return True

    return atual is not None and atual.upper() in {
        "IF", "WHILE", "FOR", "REPEAT", "BEGIN"
    }


def erro_ponto_virgula_ausente():
    """Registra erro quando um novo comando aparece sem o separador ';'."""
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
    # Identificadores podem representar variáveis ou chamadas de função.
    if aceita_classe("V"):
        if aceita("("):
            if palavra_atual() != ")":
                if not estado_expressao():
                    return False

                while aceita(","):
                    if not estado_expressao():
                        return False

            return espera(")")

        return True

    if aceita_classe("N") or aceita_classe("L"):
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

def obter_informacoes_semanticas():
    """Devolve uma cópia das declarações recolhidas pelo sintático.

    A estrutura será utilizada pelo analisador semântico na próxima etapa.
    """
    return deepcopy(informacoes_semanticas)


def classificador_sintatico(T):
    global pos_sintatico, Tabela

    Tabela = T
    pos_sintatico = 0
    erros_sintaticos.clear()
    informacoes_semanticas["variaveis_globais"].clear()
    informacoes_semanticas["constantes"].clear()
    informacoes_semanticas["tipos"].clear()
    informacoes_semanticas["funcoes"].clear()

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
