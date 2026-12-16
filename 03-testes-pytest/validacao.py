def limpar_cep(texto):
    cep_limpo = texto.replace("-", "").replace(" ", "")
    return cep_limpo


def cep_valido(texto):
    return len(texto) == 8 and texto.isdigit()
