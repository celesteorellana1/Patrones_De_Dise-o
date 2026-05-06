class EnvioCorreo:
    def enviar(self, mensaje):
        return f"Enviando correo: {mensaje}"

class EnvioSMS:
    def enviar(self, mensaje):
        return f"Enviando SMS: {mensaje}"

class Notificacion:
    def __init__(self, canal):
        self.canal = canal

    def notificar(self, mensaje):
        return self.canal.enviar(mensaje)

notificacion = Notificacion(EnvioCorreo())
print(notificacion.notificar("Tiene una multa pendiente"))