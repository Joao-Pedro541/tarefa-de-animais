
class animal:
    def __init__(self,nome:str,idade:str):
        self.name = nome
        self.years = idade

    def emitir_som(self):
        print(f"O animal {self.name} emitiu um som genérico.")

class cachorro(animal):
    def emitir_som(self):
        print(f"O cachorro {self.name} latiu!")

class gato(animal):
    def emitir_som(self):
        print(f"O gato {self.name} miou!")

matias = animal("Mathias", "10")
doug = cachorro("doug","11")
kit = gato("kitty", "7")

matias.emitir_som()
doug.emitir_som()
kit.emitir_som()
        
        