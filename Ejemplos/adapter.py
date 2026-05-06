class ServicioPagoExterno:
    def pagar_en_linea(self, cantidad):
        return f"Pago externo realizado por Q{cantidad}"

class AdaptadorPago:
    def __init__(self, servicio):
        self.servicio = servicio

    def pagar(self, monto):
        return self.servicio.pagar_en_linea(monto)

servicio_externo = ServicioPagoExterno()
pago = AdaptadorPago(servicio_externo)

print(pago.pagar(300))