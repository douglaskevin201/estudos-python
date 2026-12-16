# Consulta de CEP com Python (ViaCEP)

> **Aviso:** Este projeto é **apenas um exercício prático de estudo** sobre consumo de APIs REST, tratamento de exceções e manipulação de arquivos JSON em Python. Não tem finalidade comercial ou de produção.

## Sobre o Projeto

Um script simples em linha de comando (CLI) que consulta dados de endereço a partir de um CEP utilizando a API pública do [ViaCEP](https://viacep.com.br/) e salva o histórico de buscas válidas em um arquivo local (`consultas.json`).

## Funcionalidades e Conceitos Praticados

* **Validação de entrada:** Limpeza de caracteres (`-` e espaços) e verificação de formato (8 dígitos numéricos).
* **Requisições HTTP:** Uso da biblioteca `requests` com definição de *timeout* e verificação de status (`raise_for_status()`).
* **Tratamento de erros:** Captura de falhas de conexão (`RequestException`), arquivo inexistente (`FileNotFoundError`) e CEPs não encontrados na base (`"erro" in dados`).
* **Persistência em JSON:** Leitura e escrita incremental em um arquivo `consultas.json` mantendo a formatação legível (`indent=2`) e acentuação (`ensure_ascii=False`).

## Pré-requisitos

* Python 3.x instalado
* Biblioteca `requests`

Para instalar a dependência, execute:

```bash
pip install requests