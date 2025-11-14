from src.services.EstoqueService import EstoqueService

def main():
    estoque = EstoqueService()
    
    # Cadastrar alguns veículos
    print(estoque.cadastrar_veiculo("Toyota", "Corolla", 2022, 85000, "Prata"))
    print(estoque.cadastrar_veiculo("Honda", "Civic", 2023, 95000, "Preto"))
    print(estoque.cadastrar_veiculo("Ford", "Fiesta", 2020, 45000, "Vermelho", 30000))
    
    # Listar veículos
    print("\n--- Veículos em estoque ---")
    for veiculo in estoque.listar_veiculos():
        print(veiculo)
    
    # Buscar por marca
    print("\n--- Toyotas em estoque ---")
    toyotas = estoque.buscar_por_marca("Toyota")
    for toyota in toyotas:
        print(toyota)

if __name__ == "__main__":
    main()
