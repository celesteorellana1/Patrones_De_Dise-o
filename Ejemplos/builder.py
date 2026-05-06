class Multa:
    def __init__(self):
        self.placa = ""
        self.monto = 0
        self.descripcion = ""

class MultaBuilder:
    def __init__(self):
        self.multa = Multa()

    def agregar_placa(self, placa):
        self.multa.placa = placa
        return self

    def agregar_monto(self, monto):
        self.multa.monto = monto
        return self

    def agregar_descripcion(self, descripcion):
        self.multa.descripcion = descripcion
        return self

    def construir(self):
        return self.multa

multa = (
    MultaBuilder()
    .agregar_placa("P123ABC")
    .agregar_monto(500)
    .agregar_descripcion("Exceso de velocidad")
    .construir()
)

print(multa.placa)
print(multa.monto)
print(multa.descripcion)