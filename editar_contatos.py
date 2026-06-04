import utilitario 
import tabela
from rich import print
def adicionar_contato():
    try:
        contato = utilitario.carregar()
        
        ids_usados = [c["id"] for c in contato]
        novo_id = 1
        while novo_id in ids_usados:
            novo_id += 1
        
       
        coletar_info = {
            "id":           novo_id,
            "nome":         input("nome: ").capitalize().strip(),
            "sobrenome":    input("sobrenome: ").capitalize().strip(),
            "idade":        int(input('idade: ')),
            "telefone":     input("telefone: ").strip(),
            "email":        input("email: ").strip(),
            "cidade":       input("cidade:").capitalize().strip(),
            "estado":       input ("estado: ").upper().strip()
        }
        contato.append(coletar_info)
        utilitario.salvar(contato)
        print('CONTATO ADICIONADO COM SUCESSO')

    except ValueError:
        print("Entrada inválida. Por favor, tente novamente.")

def listar_contato():
    return utilitario.carregar()



def remover_contato():
    
    try:
        contato = utilitario.carregar()
        id = int(input("Digite o ID do contato que deseja remover: "))
        for c in contato:
            if c["id"] == id:
                contato.remove(c)
                utilitario.salvar(contato)
                print("Contato removido com sucesso.")
                return
            
        print("ID inválido.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número correspondente ao ID do contato que deseja remover.")



def buscar_contato():
    try:
        contato = utilitario.carregar()
        id = int(input("Digite o ID do contato que deseja buscar: "))
        
        for c in contato:
            if c["id"] == id:
                tabela.tabela([c])
                return
        print("Contato não encontrado.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número correspondente ao ID do contato que deseja buscar.")


