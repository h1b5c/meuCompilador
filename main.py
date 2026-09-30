from lexico import *
from sintatico import *

programa = open("programa.pas", "r")

Tabela = {
    'palavra': [],
    'linha': [],
    'classe': [],
}

classificador_lexico(programa, Tabela)

programa.close()

imprimir_tabela(Tabela)

classificador_sintatico(Tabela)