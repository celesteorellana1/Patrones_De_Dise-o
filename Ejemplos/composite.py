class Permiso:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self):
        return self.nombre

class GrupoPermisos:
    def __init__(self):
        self.permisos = []

    def agregar(self, permiso):
        self.permisos.append(permiso)

    def mostrar(self):
        for permiso in self.permisos:
            print(permiso.mostrar())

crear_multa = Permiso("Crear multa")
ver_reportes = Permiso("Ver reportes")

admin = GrupoPermisos()
admin.agregar(crear_multa)
admin.agregar(ver_reportes)

admin.mostrar()