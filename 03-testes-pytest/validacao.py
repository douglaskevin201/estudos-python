def limpar_cep(texto):
    cep_limpo = texto.replace("-", "").replace(" ", "")
    return cep_limpo


def cep_valido(texto):
    cep_validado = texto
    if len(cep_validado) != 8 or not cep_validado.isdigit():
        return False   
    else:
        return True
