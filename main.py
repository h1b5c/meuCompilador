import sys

from lexico import classificador_lexico, imprimir_tabela
from sintatico import classificador_sintatico, obter_informacoes_semanticas
from semantico import classificador_semantico


ARQUIVO_PROGRAMA = sys.argv[1] if len(sys.argv) > 1 else "programa.pas"


def main():
    tabela = {
        "palavra": [],
        "linha": [],
        "classe": [],
    }

    print("\n================= ANALISE LEXICA - INICIO =================")
    try:
        with open(ARQUIVO_PROGRAMA, "r", encoding="utf-8") as programa:
            classificador_lexico(programa, tabela)
    except FileNotFoundError:
        print(f"Arquivo '{ARQUIVO_PROGRAMA}' nao encontrado.")
        return

    imprimir_tabela(tabela)
    print("================= ANALISE LEXICA - FIM =================\n")

    print("================= ANALISE SINTATICA - INICIO =================")
    sintaxe_valida = classificador_sintatico(tabela)
    print("================= ANALISE SINTATICA - FIM =================\n")

    if not sintaxe_valida:
        print("Analise semantica nao executada porque existem erros sintaticos.")
        return

    print("================= ANALISE SEMANTICA - INICIO =================")
    informacoes = obter_informacoes_semanticas()
    classificador_semantico(tabela, informacoes)
    print("================= ANALISE SEMANTICA - FIM =================\n")


if __name__ == "__main__":
    main()
