from typing import List, Dict, Optional

estoque: List[Dict] = []

def adicionar_produto(descricao: str, quantidade: int, valor: float) -> None:
    estoque.append({
        "descricao": descricao,
        "quantidade": quantidade,
        "valor": valor
    })

def consultar_estoque(descricao: str) -> Optional[Dict]:
    for produto in estoque:
        if produto["descricao"].lower() == descricao.lower():
            return produto
    return None

def atualizar_preco(descricao: str, novo_valor: float) -> None:
    for produto in estoque:
        if produto["descricao"].lower() == descricao.lower():
            produto["valor"] = novo_valor
            print("Preço atualizado!")
            return
    print("Produto não encontrado.")


adicionar_produto("Mouse", 10, 50.0)
adicionar_produto("Teclado", 5, 120.0)


while True:
    print("1 - Consultar produto")
    print("2 - Atualizar preço")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do produto: ")
        produto = consultar_estoque(nome)

        if produto:
            print(produto)
        else:
            print("Produto não encontrado.")

    elif opcao == "2":
        nome = input("Digite o produto que deseja alterar: ")
        novo_preco = float(input("Digite o novo preço: "))
        atualizar_preco(nome, novo_preco)

    elif opcao == "3":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida.")