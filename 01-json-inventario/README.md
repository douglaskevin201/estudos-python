
## O que o programa faz
Este script gerencia uma lista simples de inventário de equipamentos em Python. Ao ser executado, ele:
1. Tenta carregar os dados existentes do arquivo 'inventario.json'.
2. Caso o arquivo ainda não ecista ou esteja vazio, inicializza o inventário com uma lista padrão de itens ('tela', 'fone' e 'mouse').
3. Gera automaricamente um novo id sequencial e adiciona um novo item ('gabinete', com status 'quebrado') à lista.
4. Salva a lista atualizada em formato JSON e exibe todos os itens registrados no terminal.

