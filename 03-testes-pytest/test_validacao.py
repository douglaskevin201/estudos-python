from validacao import limpar_cep, cep_valido


def test_limpar_cep():
    assert limpar_cep("01001-000") == "01001000"


def test_cep_valido():
    assert cep_valido("01001000") == True

def test_cep_curto_invalido():
    assert cep_valido("123") == False

def test_cep_com_letras_invalido():
    assert cep_valido("abcdefgh") == False

def test_limpar_espaco_cep():
    assert limpar_cep("0100 1000") == "01001000"

def test_cep_vazio_invalido():
    assert cep_valido("") == False