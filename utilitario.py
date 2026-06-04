import json
import os
def salvar(contatos):
    
    with open("contatos.json","w", encoding="utf-8") as arquivo:
        json.dump(contatos,arquivo,indent=4, ensure_ascii=False)

def carregar():
    if not os.path.exists("contatos.json"):
        return []

    with open("contatos.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
