class BotonAdmin:
    def mostrar(self):
        return "Botón para administrador"

class MenuAdmin:
    def mostrar(self):
        return "Menú de administrador"

class FabricaAdmin:
    def crear_boton(self):
        return BotonAdmin()

    def crear_menu(self):
        return MenuAdmin()

fabrica = FabricaAdmin()

boton = fabrica.crear_boton()
menu = fabrica.crear_menu()

print(boton.mostrar())
print(menu.mostrar())