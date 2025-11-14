from src.models.Veiculo import Veiculo

class EstoqueService:
    def __init__(self):
        self.veiculos = []
    
    def cadastrar_veiculo(self, marca, modelo, ano, preco, cor, quilometragem=0):
        novo_veiculo = Veiculo(marca, modelo, ano, preco, cor, quilometragem)
        self.veiculos.append(novo_veiculo)
        return f"Veículo {modelo} cadastrado com sucesso!"
    
    def listar_veiculos(self):
        return [str(veiculo) for veiculo in self.veiculos]
    
    def buscar_por_marca(self, marca):
        return [veiculo for veiculo in self.veiculos if veiculo.marca.lower() == marca.lower()]