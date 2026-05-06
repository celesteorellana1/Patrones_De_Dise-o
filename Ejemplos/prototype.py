import copy

class Reporte:
    def __init__(self, titulo, formato):
        self.titulo = titulo
        self.formato = formato

reporte_base = Reporte("Reporte de multas", "PDF")

reporte_copia = copy.copy(reporte_base)
reporte_copia.titulo = "Reporte de multas pagadas"

print(reporte_base.titulo)
print(reporte_copia.titulo)