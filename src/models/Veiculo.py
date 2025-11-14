class Veiculo:
    def __init__(self, marca, modelo, ano, preco, cor, quilometragem=0):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.preco = preco
        self.cor = cor
        self.quilometragem = quilometragem
        self.status = "DISPONIVEL"
        self.data_cadastro = "2024-01-01"
    
    def calcular_depreciacao(self):
        """Calcula depreciação de 10% ao ano"""
        anos_uso = 2024 - self.ano
        return self.preco * (0.9 ** anos_uso)
    
    def verificar_disponibilidade(self):
        return self.status == "DISPONIVEL"
    
    def __str__(self):
        return f"{self.marca} {self.modelo} {self.ano} - R$ {self.preco}"