class ReportePDF:
    def generar(self):
        return "Generando reporte en PDF"

class ReporteExcel:
    def generar(self):
        return "Generando reporte en Excel"

def crear_reporte(tipo):
    if tipo == "pdf":
        return ReportePDF()
    elif tipo == "excel":
        return ReporteExcel()

reporte = crear_reporte("pdf")
print(reporte.generar())