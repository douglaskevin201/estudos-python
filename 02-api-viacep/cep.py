import requests, json

cep = input("Digite o CEP: ").replace("-", "").replace(" ", "")
if len(cep) != 8 or not cep.isdigit():
    print("CEP INVALIDO! O CEP deve conter exatamente 8 digitos numéricos.")
else:
    try:
        resposta = requests.get(f"https://viacep.com.br/ws/{cep}/json/", timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
        if "erro" in dados:
            print("CEP não encontrado")     

        else:    
            print(dados["logradouro"], dados["bairro"], dados["localidade"], dados["uf"])
            try:
                with open("consultas.json", "r", encoding="utf-8") as arquivo:
                    consultas = json.load(arquivo)
            except FileNotFoundError:
                consultas = []

            consultas.append(dados)
             
            with open("consultas.json", "w", encoding="utf-8") as arquivo:
                json.dump(consultas, arquivo, indent=2, ensure_ascii=False) 
            
                      
    except requests.exceptions.RequestException as erro:
        print("Falha na consulta: ", erro)
    
               