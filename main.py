from lexico import *
from sintatico import *

print("\n\n")
print("================= ANÁLISE LÉXICA - INÍCIO =================")
Tabela = {
    'palavra': [],
    'linha': [],
    'classe': [],
}

programa = open("programa.pas", "r")
classificador_lexico(programa, Tabela)
programa.close()

imprimir_tabela(Tabela)
print("================= ANÁLISE LÉXICA - FIM =================")
print("\n\n")


print("================= ANÁLISE SINTÁTICA - Início =================")
classificador_sintatico(Tabela)
print("================= ANÁLISE SINTÁTICA - FIM =================")
print("\n\n")


print("================= ANÁLISE SEMÂNTICA - Início =================")
classificador_sintatico(Tabela)
print("================= ANÁLISE SEMÂNTICA - FIM =================")
print("\n\n")