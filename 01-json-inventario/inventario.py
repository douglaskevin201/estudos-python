import json

try:
    with open("inventario.json", "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
        
except FileNotFoundError:
    dados = []


if not dados:
    dados = [
    {"id": 1, "nome": "tela", "status": "funcionando"},
    {"id": 2, "nome": "fone", "status": "funcionando"},
    {"id": 3, "nome": "mouse", "status": "funcionando"},
]   
    
novo_id = len(dados) + 1

dados.append({"id": novo_id, "nome": "gabinete", "status": "quebrado"})    

with open("inventario.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=2, ensure_ascii=False)

for i in dados:
    print(i)




