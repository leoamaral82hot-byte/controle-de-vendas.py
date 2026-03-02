# Sistema de Controle de Vendas
# Variáveis para armazenar os dados das vendas
vendas = []
# Função para adicionar uma venda
def adicionar_vendas():
    produto = input("Digite o nome do produto: ")
    valor = float(input("Digite o valor da venda: "))
    vendas.append((produto, valor))
# Função para exibir o relatório de vendas
def exibir_relatorio():
    print("\nRelatório de vendas:")
    total_vendas = 0
    for produto, valor in vendas:
        print(f"produto: {produto}, valor: R${valor:.2f}")
        total_vendas += valor
    print(f"Total de vendas: R${total_vendas:.2f}")
# Função principal do sistema
def main():
    while True:
        print("\n1. adicionar venda")
        print("2. exibir relatório")
        print("3. sair")
        escolha = input("Escolha uma opção: ")
        if escolha == '1':
            adicionar_vendas()
        elif escolha == '2':
            exibir_relatorio()
        elif escolha == '3':
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")
if __name__ == "__main__":
    main()
