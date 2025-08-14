class libro:
    def __init__(self, titulo, autor , anio ,codigo):
        self.titulo = titulo
        self.autor =autor
        self.anio = anio
        self.codigo = codigo
        self.disponible= True


    def __str__(self):
         estado= "Disponible" if self.disponible else "pestado"
         return f"[{self.codigo}] {self.titulo} -{self.autor}({self.anio}) -{estado}"

class usuario:
    def __init__(self , nombre, carnet,  carrera ):
        self.nombre = nombre
        self.carnet = carnet
        self.carrera = carrera

    def __str__(self):
        return f"{self.nombre}(carnet: {self.carnet} , carrera:{self.carrera})"


