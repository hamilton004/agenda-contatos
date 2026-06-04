from rich import print
from rich.table import Table

def tabela(contatos):
    tabela = Table(
        title="AGENDA DE CONTATOS",
        show_lines=True,
        style="white on black",
        
    )
    tabela.add_column("ID", justify="center",style='white on black', no_wrap=True)
    tabela.add_column("NOME", justify="center", style='white on black', no_wrap=True)
    tabela.add_column("SOBRENOME", justify="center", style='white on black', no_wrap=True)
    tabela.add_column("IDADE", justify="center",  style='white on black', no_wrap=True)
    tabela.add_column("TELEFONE", justify="center", style='white on black', no_wrap=True)
    tabela.add_column("EMAIL", justify="center",  style='white on black', no_wrap=True)
    tabela.add_column("CIDADE", justify="center", style='white on black', no_wrap=True)
    tabela.add_column("ESTADO", justify="center",  style='white on black', no_wrap=True)

    for contato in sorted(contatos, key=lambda i: i["id"]):
        tabela.add_row(
            str(contato["id"]),
            contato["nome"],
            contato["sobrenome"],
            str(contato["idade"]),
            contato["telefone"],
            contato["email"],
            contato["cidade"],
            contato["estado"]
        )
    print(tabela)
