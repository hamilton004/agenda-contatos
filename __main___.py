import editar_contatos
import utilitario
import tabela
from rich import panel,print
import os


def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def menu():
    print(panel.Panel("""
1 - Adicionar contato
2 - Listar contatos
3 - Buscar contato
4 - Remover contato
5 - Sair
""", title="AGENDA",width=30,style="white on black"))
    
while True:

    try:        
        limpar()
        menu()
        opcao = int(input('digite a opção desejada:'))
        match opcao:
            case 1:
                editar_contatos.adicionar_contato()
            case 2:
                tabela.tabela(utilitario.carregar())
            case 3:
                editar_contatos.buscar_contato()
            case 4:
                editar_contatos.remover_contato()
            case 5:
                print("Saindo...")
                break
            case _:
                print("[red]Opção inválida. Por favor, tente novamente.[/]")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número correspondente à opção desejada.")
  
    finally:
        input("Pressione Enter para continuar...")
    