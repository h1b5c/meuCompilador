# ANALISADOR SEMANTICO
# Verifica declaracoes, escopos, atribuicoes, expressoes e chamadas de funcao.

from dataclasses import dataclass

CATEGORIAS = {
    "G": "Variavel global",
    "F": "Funcao",
    "FL": "Parametro por valor",
    "FR": "Parametro por referencia",
    "VF": "Variavel local",
    "C": "Constante",
    "T": "Tipo",
    "RETORNO": "Retorno da funcao",
}

TIPOS_NUMERICOS = {"INTEGER", "REAL"}
OPERADORES = {
    "=": 1, "<>": 1, "<": 1, "<=": 1, ">": 1, ">=": 1,
    "+": 2, "-": 2, "OR": 2,
    "*": 3, "/": 3, "DIV": 3, "MOD": 3, "AND": 3,
}
FUNCOES_PREDEFINIDAS = {"WRITE", "WRITELN", "READ", "READLN"}

class TabelaSimbolos:

    def __init__(self):
        self.escopos = [{"nome": "GLOBAL", "simbolos": {}}]
        self.pilha_escopos = [0]
        self.erros = []

    @staticmethod
    def normalizar(nome):
        return str(nome).upper()

    @property
    def escopo_atual(self):
        return self.escopos[self.pilha_escopos[-1]]["nome"]

    def abrir_escopo(self, nome):
        nome = self.normalizar(nome)
        self.escopos.append({"nome": nome, "simbolos": {}})
        self.pilha_escopos.append(len(self.escopos) - 1)

    def fechar_escopo(self):
        if len(self.pilha_escopos) == 1:
            self.erros.append("Nao e permitido fechar o escopo global.")
            return False
        self.pilha_escopos.pop()
        return True

    def declarar(self, nome, categoria, tipo, linha=None, modo=None,
                 parametros=None, valor=None):
        nome = self.normalizar(nome)
        escopo = self.escopos[self.pilha_escopos[-1]]
        if nome in escopo["simbolos"]:
            detalhe = f" na linha {linha}" if linha is not None else ""
            self.erros.append(
                f"Identificador '{nome}' declarado mais de uma vez "
                f"no escopo '{escopo['nome']}'{detalhe}."
            )
            return False

        escopo["simbolos"][nome] = {
            "nome": nome,
            "categoria": categoria,
            "tipo": (str(tipo).upper() if tipo is not None else None),
            "escopo": escopo["nome"],
            "linha": linha,
            "modo": modo,
            "parametros": parametros or [],
            "valor": valor,
        }
        return True

    def buscar_no_escopo_atual(self, nome):
        nome = self.normalizar(nome)
        return self.escopos[self.pilha_escopos[-1]]["simbolos"].get(nome)

    def buscar_global(self, nome):
        return self.escopos[0]["simbolos"].get(self.normalizar(nome))

    def buscar(self, nome):
        nome = self.normalizar(nome)
        for indice in reversed(self.pilha_escopos):
            simbolo = self.escopos[indice]["simbolos"].get(nome)
            if simbolo is not None:
                return simbolo
        return None

    def declarar_variavel_global(self, nome, tipo, linha=None):
        if len(self.pilha_escopos) != 1:
            self.erros.append("Variaveis globais devem ficar no escopo GLOBAL.")
            return False
        return self.declarar(nome, "G", tipo, linha)

    def declarar_funcao(self, nome, tipo_retorno, parametros=None, linha=None):
        if len(self.pilha_escopos) != 1:
            self.erros.append("Funcoes devem ser declaradas no escopo GLOBAL.")
            return False
        return self.declarar(
            nome, "F", tipo_retorno, linha, parametros=parametros
        )

    def declarar_parametro(self, nome, tipo, modo="VALOR", linha=None):
        modo = str(modo).upper()
        categoria = "FR" if modo in {"VAR", "REFERENCIA"} else "FL"
        return self.declarar(nome, categoria, tipo, linha, modo=modo)

    def declarar_variavel_local(self, nome, tipo, linha=None):
        if len(self.pilha_escopos) == 1:
            self.erros.append("Variaveis locais exigem um escopo de funcao.")
            return False
        return self.declarar(nome, "VF", tipo, linha)

    def imprimir(self):
        print("\nTABELA DE SIMBOLOS")
        print(f"{'IDENTIFICADOR':<18} {'CATEGORIA':<10} {'TIPO':<18} {'ESCOPO':<14} {'MODO':<13}")
        print("-" * 78)
        for escopo in self.escopos:
            for simbolo in escopo["simbolos"].values():
                print(
                    f"{simbolo['nome']:<18} "
                    f"{simbolo['categoria']:<10} "
                    f"{str(simbolo['tipo'] or '-'): <18} "
                    f"{escopo['nome']:<14} "
                    f"{str(simbolo['modo'] or '-'): <13}"
                )


@dataclass
class ResultadoExpressao:
    tipo: str
    lvalue: bool = False
    identificador: str = None
    linha: int = 0


class AnalisadorSemantico:
    def __init__(self, tabela_tokens, informacoes):
        self.palavras = tabela_tokens.get("palavra", [])
        self.classes = tabela_tokens.get("classe", [])
        self.linhas = tabela_tokens.get("linha", [])
        self.informacoes = informacoes or {}
        self.pos = 0
        self.erros = []
        self.tabela = TabelaSimbolos()
        self.funcoes = {}
        self.tipos_globais = {}
        self.tipos_locais = {}
        self.funcao_atual = None
        self._montar_tabela_global()

    # ------------------------------------------------------------
    # Acesso aos tokens e mensagens
    # ------------------------------------------------------------
    def atual(self):
        return self.palavras[self.pos] if self.pos < len(self.palavras) else None

    def classe(self):
        return self.classes[self.pos] if self.pos < len(self.classes) else None

    def linha(self):
        return self.linhas[self.pos] if self.pos < len(self.linhas) else (self.linhas[-1] if self.linhas else 0)

    def olhar(self, deslocamento=1):
        indice = self.pos + deslocamento
        return self.palavras[indice] if indice < len(self.palavras) else None

    def avancar(self):
        palavra = self.atual()
        if self.pos < len(self.palavras):
            self.pos += 1
        return palavra

    def aceitar(self, palavra):
        if self.atual() is not None and self.atual().upper() == palavra.upper():
            self.avancar()
            return True
        return False

    def erro(self, mensagem, linha=None):
        numero = self.linha() if linha is None else linha
        self.erros.append(f"Linha {numero}: {mensagem}")

    def esperar(self, palavra):
        if self.aceitar(palavra):
            return True
        self.erro(f"Esperado '{palavra}' durante a analise semantica.")
        return False

    # ------------------------------------------------------------
    # Tipos e tabela de simbolos
    # ------------------------------------------------------------
    def _resolver_tipo(self, tipo, locais=None, visitados=None):
        if tipo is None:
            return "ERRO"
        tipo = str(tipo).upper()
        locais = locais if locais is not None else self.tipos_locais
        visitados = visitados or set()
        if tipo in visitados:
            return "ERRO"
        if tipo in {"INTEGER", "REAL", "BOOLEAN", "CHAR", "STRING"}:
            return tipo
        if tipo.startswith("ARRAY[") and " OF " in tipo:
            return tipo
        if tipo in locais:
            return self._resolver_tipo(locais[tipo], locais, visitados | {tipo})
        if tipo in self.tipos_globais:
            return self._resolver_tipo(self.tipos_globais[tipo], {}, visitados | {tipo})
        return "ERRO"

    def _tipo_conhecido(self, tipo, locais=None, visitados=None):
        if tipo is None:
            return False
        tipo = str(tipo).upper()
        locais = locais if locais is not None else self.tipos_locais
        visitados = visitados or set()

        if tipo in {"INTEGER", "REAL", "BOOLEAN", "CHAR", "STRING"}:
            return True
        if tipo.startswith("ARRAY[") and " OF " in tipo:
            tipo_elemento = tipo.rsplit(" OF ", 1)[1]
            return self._tipo_conhecido(tipo_elemento, locais, visitados)
        if tipo in visitados:
            return False
        if tipo in locais:
            return self._tipo_conhecido(locais[tipo], locais, visitados | {tipo})
        if tipo in self.tipos_globais:
            return self._tipo_conhecido(
                self.tipos_globais[tipo], {}, visitados | {tipo}
            )
        return False

    def _inferir_tipo_constante(self, constante):
        tipo = constante.get("tipo")
        if tipo:
            return self._resolver_tipo(tipo, self.tipos_locais)
        valor = str(constante.get("valor", "")).strip()
        if valor.startswith("-"):
            valor = valor[1:].strip()
        if valor.upper() in {"TRUE", "FALSE"}:
            return "BOOLEAN"
        if valor.startswith("'") and valor.endswith("'"):
            return "CHAR" if len(valor[1:-1]) == 1 else "STRING"
        if valor.replace(".", "", 1).isdigit():
            return "REAL" if "." in valor else "INTEGER"
        # Uma constante pode referenciar outra constante declarada antes dela.
        if valor and valor.replace("_", "").isalnum():
            anterior = self.tabela.buscar(valor)
            if anterior and anterior.get("categoria") == "C":
                return anterior.get("tipo") or "ERRO"
        return "ERRO"

    def _montar_tabela_global(self):
        # Tipos definidos pelo usuario sao registrados antes das variaveis.
        for tipo in self.informacoes.get("tipos", []):
            nome = tipo["nome"].upper()
            self.tipos_globais[nome] = tipo.get("tipo")
            self.tabela.declarar(nome, "T", tipo.get("tipo"), tipo.get("linha"))

        for tipo in self.informacoes.get("tipos", []):
            if not self._tipo_conhecido(tipo["nome"], {}):
                self.erro(
                    f"Definicao de tipo invalida ou ciclica para '{tipo['nome']}'.",
                    tipo.get("linha"),
                )

        for constante in self.informacoes.get("constantes", []):
            tipo = self._inferir_tipo_constante(constante)
            if tipo == "ERRO":
                self.erro(
                    f"O valor da constante '{constante['nome']}' nao e um literal "
                    "ou uma constante previamente declarada.",
                    constante.get("linha"),
                )
            self.tabela.declarar(
                constante["nome"], "C", tipo,
                constante.get("linha"), valor=constante.get("valor")
            )

        for variavel in self.informacoes.get("variaveis_globais", []):
            tipo_original = variavel.get("tipo")
            if not self._tipo_conhecido(tipo_original, {}):
                self.erro(
                    f"Tipo '{tipo_original}' da variavel '{variavel['nome']}' nao foi declarado.",
                    variavel.get("linha"),
                )
            tipo = self._resolver_tipo(tipo_original, {})
            self.tabela.declarar(
                variavel["nome"], "G", tipo, variavel.get("linha")
            )

        # Todas as assinaturas sao registradas antes de analisar os corpos,
        # permitindo chamadas recursivas e chamadas entre funcoes.
        for funcao in self.informacoes.get("funcoes", []):
            nome = funcao["nome"].upper()
            parametros = []
            for parametro in funcao.get("parametros", []):
                tipo_parametro = parametro.get("tipo")
                if not self._tipo_conhecido(tipo_parametro, {}):
                    self.erro(
                        f"Tipo '{tipo_parametro}' do parametro '{parametro['nome']}' "
                        f"da funcao '{nome}' nao foi declarado.",
                        parametro.get("linha"),
                    )
                parametros.append({
                    "nome": parametro["nome"].upper(),
                    "tipo": self._resolver_tipo(tipo_parametro, {}),
                    "modo": parametro.get("modo", "VALOR").upper(),
                })
            retorno_original = funcao.get("tipo_retorno")
            if not self._tipo_conhecido(retorno_original, {}):
                self.erro(
                    f"Tipo de retorno '{retorno_original}' da funcao '{nome}' "
                    "nao foi declarado.",
                    funcao.get("linha"),
                )
            tipo_retorno = self._resolver_tipo(retorno_original, {})
            declarada = self.tabela.declarar(
                nome, "F", tipo_retorno, funcao.get("linha"),
                parametros=parametros
            )
            if declarada:
                self.funcoes[nome] = {
                    **funcao,
                    "nome": nome,
                    "tipo_retorno_resolvido": tipo_retorno,
                    "parametros_resolvidos": parametros,
                }

    def _preparar_escopo_funcao(self, funcao):
        nome = funcao["nome"].upper()
        self.tabela.abrir_escopo(nome)
        self.funcao_atual = nome
        self.tipos_locais = {
            item["nome"].upper(): item.get("tipo")
            for item in funcao.get("tipos", [])
        }

        for tipo in funcao.get("tipos", []):
            self.tabela.declarar(tipo["nome"], "T", tipo.get("tipo"), tipo.get("linha"))
        for tipo in funcao.get("tipos", []):
            if not self._tipo_conhecido(tipo["nome"], self.tipos_locais):
                self.erro(
                    f"Definicao de tipo local invalida ou ciclica para '{tipo['nome']}'.",
                    tipo.get("linha"),
                )

        for constante in funcao.get("constantes", []):
            tipo = self._inferir_tipo_constante(constante)
            if tipo == "ERRO":
                self.erro(
                    f"O valor da constante local '{constante['nome']}' nao e valido.",
                    constante.get("linha"),
                )
            self.tabela.declarar(
                constante["nome"], "C", tipo,
                constante.get("linha"), valor=constante.get("valor")
            )

        for parametro in funcao.get("parametros", []):
            modo = parametro.get("modo", "VALOR").upper()
            categoria = "FR" if modo in {"REFERENCIA", "VAR"} else "FL"
            tipo_original = parametro.get("tipo")
            if not self._tipo_conhecido(tipo_original, self.tipos_locais):
                self.erro(
                    f"Tipo '{tipo_original}' do parametro '{parametro['nome']}' "
                    f"da funcao '{nome}' nao foi declarado.",
                    parametro.get("linha"),
                )
            tipo = self._resolver_tipo(tipo_original, self.tipos_locais)
            self.tabela.declarar(
                parametro["nome"], categoria, tipo,
                parametro.get("linha"), modo=modo
            )

        for variavel in funcao.get("variaveis_locais", []):
            tipo_original = variavel.get("tipo")
            if not self._tipo_conhecido(tipo_original, self.tipos_locais):
                self.erro(
                    f"Tipo '{tipo_original}' da variavel local '{variavel['nome']}' "
                    f"na funcao '{nome}' nao foi declarado.",
                    variavel.get("linha"),
                )
            tipo = self._resolver_tipo(tipo_original, self.tipos_locais)
            self.tabela.declarar(
                variavel["nome"], "VF", tipo, variavel.get("linha")
            )


    @staticmethod
    def _compativel(destino, origem):
        if destino == "ERRO" or origem == "ERRO":
            return True  # evita mensagens em cascata depois de um erro anterior
        if destino == origem:
            return True
        if destino == "REAL" and origem == "INTEGER":
            return True
        if destino == "STRING" and origem == "CHAR":
            return True
        return False

    @staticmethod
    def _numerico(tipo):
        return tipo in TIPOS_NUMERICOS

    # ------------------------------------------------------------
    # Percurso das declaracoes do programa
    # ------------------------------------------------------------
    def _pular_declaracoes(self):
        while self.atual() and self.atual().upper() in {"CONST", "TYPE", "VAR"}:
            secao = self.avancar().upper()
            if secao in {"CONST", "TYPE"}:
                separador = "="
            else:
                separador = ":"

            while self.classe() == "V":
                # Uma nova declaracao comeca por identificador seguido de
                # '=' (CONST/TYPE) ou por identificador/lista seguida de ':'.
                if secao in {"CONST", "TYPE"} and self.olhar() != separador:
                    break
                if secao == "VAR":
                    # O primeiro nome e seguido por ':' ou ','.
                    if self.olhar() not in {":", ","}:
                        break
                while self.atual() is not None and self.atual() != ";":
                    self.avancar()
                if not self.aceitar(";"):
                    break

    def _pular_cabecalho_funcao(self):
        # FUNCTION ja foi consumido. Pula nome, parametros, retorno e ';'.
        if self.classe() == "V":
            self.avancar()
        if self.aceitar("("):
            profundidade = 1
            while self.atual() is not None and profundidade:
                atual = self.avancar()
                if atual == "(":
                    profundidade += 1
                elif atual == ")":
                    profundidade -= 1
        if self.aceitar(":"):
            while self.atual() is not None and self.atual() != ";":
                self.avancar()
        self.aceitar(";")

    def _analisar_programa(self):
        if self.aceitar("PROGRAM"):
            if self.classe() == "V":
                self.avancar()
            self.aceitar(";")

        self._pular_declaracoes()

        funcoes_por_nome = {f["nome"].upper(): f for f in self.informacoes.get("funcoes", [])}
        while self.aceitar("FUNCTION"):
            nome = self.atual().upper() if self.atual() else ""
            self._pular_cabecalho_funcao()
            funcao = funcoes_por_nome.get(nome)
            if funcao is None:
                # O sintatico deve fornecer os metadados; se faltarem, nao ha
                # informacao suficiente para construir o escopo da funcao.
                self.erro(f"Nao encontrei os dados semanticos da funcao '{nome}'.")
                self._pular_declaracoes()
                if self.atual() == "BEGIN":
                    self._analisar_bloco()
                    self.aceitar(";")
                continue

            self._preparar_escopo_funcao(funcao)
            self._pular_declaracoes()
            if self.atual() == "BEGIN":
                self._analisar_bloco()
            else:
                self.erro(f"Corpo da funcao '{nome}' nao encontrado.")
            self.aceitar(";")
            self.tabela.fechar_escopo()
            self.funcao_atual = None
            self.tipos_locais = {}

        if self.atual() == "BEGIN":
            self._analisar_bloco()

    # ------------------------------------------------------------
    # Comandos
    # ------------------------------------------------------------
    def _analisar_bloco(self):
        if not self.aceitar("BEGIN"):
            self.erro("Esperado BEGIN para iniciar um bloco.")
            return

        while self.atual() is not None and self.atual().upper() != "END":
            if self.aceitar(";"):
                continue
            pos_anterior = self.pos
            self._analisar_comando()
            if self.aceitar(";"):
                continue
            if self.atual() is not None and self.atual().upper() == "END":
                break
            if self.pos == pos_anterior:
                self.avancar()  # recuperacao para evitar loop infinito

        self.aceitar("END")

    def _analisar_comando(self):
        atual = self.atual()
        if atual is None:
            return
        palavra = atual.upper()

        if palavra == "BEGIN":
            self._analisar_bloco()
            return

        if palavra == "IF":
            self.avancar()
            condicao = self._expressao()
            if condicao.tipo not in {"BOOLEAN", "ERRO"}:
                self.erro(f"A condicao do IF deve ser BOOLEAN, mas recebeu {condicao.tipo}.", condicao.linha)
            self.aceitar("THEN")
            self._analisar_comando()
            if self.aceitar("ELSE"):
                self._analisar_comando()
            return

        if palavra == "WHILE":
            self.avancar()
            condicao = self._expressao()
            if condicao.tipo not in {"BOOLEAN", "ERRO"}:
                self.erro(f"A condicao do WHILE deve ser BOOLEAN, mas recebeu {condicao.tipo}.", condicao.linha)
            self.aceitar("DO")
            self._analisar_comando()
            return

        if palavra == "FOR":
            self.avancar()
            nome = self.atual().upper() if self.classe() == "V" else None
            linha = self.linha()
            if nome:
                self.avancar()
            simbolo = self._buscar(nome) if nome else None
            if simbolo is None:
                self.erro(f"Variavel de controle '{nome or '?'}' nao declarada no FOR.", linha)
            elif simbolo["categoria"] not in {"G", "VF", "FL", "FR", "RETORNO"}:
                self.erro(f"'{nome}' nao pode ser usado como variavel de controle do FOR.", linha)
            elif simbolo["tipo"] != "INTEGER":
                self.erro(f"A variavel de controle '{nome}' deve ser INTEGER, mas e {simbolo['tipo']}.", linha)

            self.aceitar(":=")
            inicio = self._expressao()
            direcao = self.atual()
            if direcao and direcao.upper() in {"TO", "DOWNTO"}:
                self.avancar()
            fim = self._expressao()
            if inicio.tipo not in {"INTEGER", "ERRO"}:
                self.erro(f"O inicio do FOR deve ser INTEGER, mas recebeu {inicio.tipo}.", inicio.linha)
            if fim.tipo not in {"INTEGER", "ERRO"}:
                self.erro(f"O limite do FOR deve ser INTEGER, mas recebeu {fim.tipo}.", fim.linha)
            self.aceitar("DO")
            self._analisar_comando()
            return

        if palavra == "REPEAT":
            self.avancar()
            while self.atual() is not None and self.atual().upper() != "UNTIL":
                if self.aceitar(";"):
                    continue
                anterior = self.pos
                self._analisar_comando()
                if self.pos == anterior:
                    self.avancar()
                if self.atual() is not None and self.atual().upper() != "UNTIL":
                    self.aceitar(";")
            self.aceitar("UNTIL")
            condicao = self._expressao()
            if condicao.tipo not in {"BOOLEAN", "ERRO"}:
                self.erro(f"A condicao do UNTIL deve ser BOOLEAN, mas recebeu {condicao.tipo}.", condicao.linha)
            return

        if self.classe() == "V":
            nome = self.avancar().upper()
            linha = self.linhas[self.pos - 1] if self.pos - 1 < len(self.linhas) else 0
            if self.aceitar(":="):
                self._analisar_atribuicao(nome, linha)
            elif self.atual() == "(":
                self._chamada_funcao(nome, linha, como_comando=True)
            else:
                self.erro(f"Comando iniciado por '{nome}' nao reconhecido.", linha)
            return

        # Um token inesperado nao deve travar a analise semantica.
        self.avancar()

    def _analisar_atribuicao(self, nome, linha):
        # Dentro de uma funcao, atribuir ao proprio nome e definir o retorno.
        if self.funcao_atual and nome == self.funcao_atual:
            simbolo = {
                "categoria": "RETORNO",
                "tipo": self.funcoes[self.funcao_atual]["tipo_retorno_resolvido"],
            }
        else:
            simbolo = self._buscar(nome)

        valor = self._expressao()
        if simbolo is None:
            self.erro(f"Identificador '{nome}' utilizado sem declaracao.", linha)
            return
        if simbolo["categoria"] == "C":
            self.erro(f"Nao e permitido alterar a constante '{nome}'.", linha)
            return
        if simbolo["categoria"] in {"T", "F"}:
            self.erro(f"'{nome}' nao e uma variavel e nao pode receber atribuicao.", linha)
            return
        if not self._compativel(simbolo["tipo"], valor.tipo):
            self.erro(
                f"Tipos incompativeis na atribuicao de '{nome}': "
                f"esperado {simbolo['tipo']}, recebido {valor.tipo}.", linha
            )

    # ------------------------------------------------------------
    # Expressoes e chamadas de funcao
    # ------------------------------------------------------------
    def _expressao(self, precedencia_minima=1):
        esquerda = self._unario()
        while self.atual() is not None:
            operador = self.atual().upper()
            precedencia = OPERADORES.get(operador)
            if precedencia is None or precedencia < precedencia_minima:
                break
            linha_operador = self.linha()
            self.avancar()
            direita = self._expressao(precedencia + 1)
            esquerda = self._combinar(operador, esquerda, direita, linha_operador)
        return esquerda

    def _unario(self):
        operador = self.atual().upper() if self.atual() is not None else None
        if operador in {"+", "-", "NOT"}:
            linha = self.linha()
            self.avancar()
            operando = self._unario()
            if operador == "NOT":
                if operando.tipo not in {"BOOLEAN", "ERRO"}:
                    self.erro(f"NOT exige BOOLEAN, mas recebeu {operando.tipo}.", linha)
                return ResultadoExpressao("BOOLEAN" if operando.tipo != "ERRO" else "ERRO", linha=linha)
            if not self._numerico(operando.tipo) and operando.tipo != "ERRO":
                self.erro(f"O operador '{operador}' exige um numero, mas recebeu {operando.tipo}.", linha)
                return ResultadoExpressao("ERRO", linha=linha)
            return ResultadoExpressao(operando.tipo, linha=linha)
        return self._primario()

    def _primario(self):
        atual = self.atual()
        if atual is None:
            return ResultadoExpressao("ERRO", linha=self.linha())

        classe = self.classe()
        linha = self.linha()
        palavra = atual.upper()

        if classe == "N":
            self.avancar()
            tipo = "REAL" if "." in atual else "INTEGER"
            return ResultadoExpressao(tipo, linha=linha)

        if classe == "L":
            self.avancar()
            conteudo = atual[1:-1] if len(atual) >= 2 else ""
            tipo = "CHAR" if len(conteudo) == 1 else "STRING"
            return ResultadoExpressao(tipo, linha=linha)

        if palavra in {"TRUE", "FALSE"}:
            self.avancar()
            return ResultadoExpressao("BOOLEAN", linha=linha)

        if palavra == "NIL":
            self.avancar()
            return ResultadoExpressao("NIL", linha=linha)

        if palavra == "NOT":
            self.avancar()
            operando = self._primario()
            if operando.tipo not in {"BOOLEAN", "ERRO"}:
                self.erro(f"NOT exige BOOLEAN, mas recebeu {operando.tipo}.", linha)
            return ResultadoExpressao("BOOLEAN", linha=linha)

        if classe == "V":
            nome = self.avancar().upper()
            if self.atual() == "(":
                return self._chamada_funcao(nome, linha)
            if self.funcao_atual and nome == self.funcao_atual:
                tipo_retorno = self.funcoes[nome]["tipo_retorno_resolvido"]
                return ResultadoExpressao(
                    tipo_retorno, lvalue=True, identificador=nome, linha=linha
                )

            simbolo = self._buscar(nome)
            if simbolo is None:
                self.erro(f"Identificador '{nome}' utilizado sem declaracao.", linha)
                return ResultadoExpressao("ERRO", linha=linha)
            if simbolo["categoria"] == "F":
                funcao = self.funcoes.get(nome)
                if funcao is not None and not funcao.get("parametros_resolvidos"):
                    return ResultadoExpressao(
                        funcao["tipo_retorno_resolvido"], linha=linha
                    )
                self.erro(f"A funcao '{nome}' precisa ser chamada com parametros.", linha)
                return ResultadoExpressao("ERRO", linha=linha)
            if simbolo["categoria"] == "T":
                self.erro(f"'{nome}' e um tipo, nao um valor.", linha)
                return ResultadoExpressao("ERRO", linha=linha)
            return ResultadoExpressao(
                simbolo["tipo"],
                lvalue=simbolo["categoria"] in {"G", "VF", "FL", "FR", "RETORNO"},
                identificador=nome,
                linha=linha,
            )

        if self.aceitar("("):
            resultado = self._expressao()
            self.aceitar(")")
            return resultado

        self.erro(f"Expressao contem elemento inesperado '{atual}'.", linha)
        self.avancar()
        return ResultadoExpressao("ERRO", linha=linha)

    def _chamada_funcao(self, nome, linha, como_comando=False):
        self.aceitar("(")
        argumentos = []
        if self.atual() != ")":
            while self.atual() is not None:
                argumentos.append(self._expressao())
                if not self.aceitar(","):
                    break
        self.aceitar(")")

        if nome in {"WRITE", "WRITELN"}:
            if not como_comando:
                self.erro(f"'{nome}' e um procedimento de saida e nao produz valor.", linha)
                return ResultadoExpressao("ERRO", linha=linha)
            return ResultadoExpressao("VOID", linha=linha)

        if nome in {"READ", "READLN"}:
            if not como_comando:
                self.erro(f"'{nome}' e um procedimento de entrada e nao produz valor.", linha)
            for argumento in argumentos:
                if not argumento.lvalue:
                    self.erro(f"O argumento de {nome} deve ser uma variavel.", argumento.linha)
            return ResultadoExpressao("VOID", linha=linha)

        funcao = self.funcoes.get(nome)
        if funcao is None:
            simbolo = self._buscar(nome)
            if simbolo is None:
                self.erro(f"Funcao '{nome}' chamada sem declaracao.", linha)
            else:
                self.erro(f"'{nome}' foi declarado, mas nao e uma funcao.", linha)
            return ResultadoExpressao("ERRO", linha=linha)

        parametros = funcao.get("parametros_resolvidos", [])
        if len(argumentos) != len(parametros):
            self.erro(
                f"A funcao '{nome}' espera {len(parametros)} argumento(s), "
                f"mas recebeu {len(argumentos)}.", linha
            )

        for indice, (argumento, parametro) in enumerate(zip(argumentos, parametros), start=1):
            esperado = parametro["tipo"]
            if parametro["modo"] == "REFERENCIA":
                if not argumento.lvalue:
                    self.erro(
                        f"O argumento {indice} da funcao '{nome}' e passado por referencia "
                        "e precisa ser uma variavel.", argumento.linha
                    )
                if argumento.tipo != esperado and argumento.tipo != "ERRO":
                    self.erro(
                        f"Tipo incompativel no argumento {indice} de '{nome}': "
                        f"esperado {esperado}, recebido {argumento.tipo}.", argumento.linha
                    )
            elif not self._compativel(esperado, argumento.tipo):
                self.erro(
                    f"Tipo incompativel no argumento {indice} de '{nome}': "
                    f"esperado {esperado}, recebido {argumento.tipo}.", argumento.linha
                )

        return ResultadoExpressao(funcao["tipo_retorno_resolvido"], linha=linha)

    def _combinar(self, operador, esquerda, direita, linha):
        a, b = esquerda.tipo, direita.tipo
        if "ERRO" in {a, b}:
            return ResultadoExpressao("ERRO", linha=linha)

        if operador in {"+", "-", "*", "/", "DIV", "MOD"}:
            if operador == "+" and a in {"CHAR", "STRING"} and b in {"CHAR", "STRING"}:
                return ResultadoExpressao("STRING", linha=linha)
            if not (self._numerico(a) and self._numerico(b)):
                self.erro(
                    f"O operador '{operador}' nao aceita os tipos {a} e {b}.", linha
                )
                return ResultadoExpressao("ERRO", linha=linha)
            if operador in {"DIV", "MOD"}:
                if a != "INTEGER" or b != "INTEGER":
                    self.erro(f"O operador '{operador}' exige operandos INTEGER.", linha)
                    return ResultadoExpressao("ERRO", linha=linha)
                return ResultadoExpressao("INTEGER", linha=linha)
            if operador == "/":
                return ResultadoExpressao("REAL", linha=linha)
            return ResultadoExpressao("REAL" if "REAL" in {a, b} else "INTEGER", linha=linha)

        if operador in {"AND", "OR"}:
            if a != "BOOLEAN" or b != "BOOLEAN":
                self.erro(
                    f"O operador '{operador}' exige operandos BOOLEAN, mas recebeu {a} e {b}.",
                    linha
                )
                return ResultadoExpressao("ERRO", linha=linha)
            return ResultadoExpressao("BOOLEAN", linha=linha)

        # Operadores relacionais sempre produzem BOOLEAN.
        compativeis = (
            (self._numerico(a) and self._numerico(b))
            or a == b
            or (a in {"CHAR", "STRING"} and b in {"CHAR", "STRING"})
        )
        if not compativeis:
            self.erro(
                f"Comparacao incompativel entre os tipos {a} e {b}.", linha
            )
            return ResultadoExpressao("ERRO", linha=linha)
        return ResultadoExpressao("BOOLEAN", linha=linha)

    # ------------------------------------------------------------
    # Utilitarios de busca e execucao
    # ------------------------------------------------------------
    def _buscar(self, nome):
        return self.tabela.buscar(nome) if nome else None

    def analisar(self):
        if not self.palavras:
            self.erros.append("Tabela de tokens vazia; analise semantica nao executada.")
        else:
            self._analisar_programa()

        self.erros.extend(self.tabela.erros)
        self.tabela.imprimir()
        print("\nANALISE SEMANTICA")
        if self.erros:
            print("Foram encontrados erros semanticos:")
            for erro in self.erros:
                print("-", erro)
            return False

        print("Programa semanticamente valido.")
        return True


ultima_tabela_simbolos = None
ultimos_erros_semanticos = []


def classificador_semantico(T, informacoes=None):
    """Executa a analise semantica sobre os tokens e dados do sintatico.

    Uso recomendado:
        classificador_sintatico(Tabela)
        dados = obter_informacoes_semanticas()
        classificador_semantico(Tabela, dados)
    """
    global ultima_tabela_simbolos, ultimos_erros_semanticos

    if informacoes is None:
        try:
            from sintatico import obter_informacoes_semanticas
            informacoes = obter_informacoes_semanticas()
        except (ImportError, AttributeError):
            informacoes = {}

    analisador = AnalisadorSemantico(T, informacoes)
    resultado = analisador.analisar()
    ultima_tabela_simbolos = analisador.tabela
    ultimos_erros_semanticos = list(analisador.erros)
    return resultado


def obter_erros_semanticos():
    return list(ultimos_erros_semanticos)


def obter_tabela_simbolos():
    return ultima_tabela_simbolos


if __name__ == "__main__":
    print("Este modulo deve ser chamado pelo main.py do compilador.")
