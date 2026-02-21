# Clase que representa un servicio de uñas
class ServicioUnas:

    # Constructor recibe el tipo de servicio elegido
    def __init__(self, servicio):
        self.servicio = servicio  # Atributo: servicio elegido

    # Método que devuelve el precio según el servicio
    def calcular_total(self):
        precios = {"uñas": 400, "Manicura": 500, "gel": 250}  # Diccionario de precios
        return precios[self.servicio]  # Retorna el precio del servicio elegido


# Pedir al usuario que escriba el servicio que eligió
servicio = input("Servicio (uñas, Manicura, gel): ")

# Crear el objeto con el servicio elegido
cliente = ServicioUnas(servicio)

# Llamar al método calcular_total y mostrar el resultado
print("Total a pagar:", cliente.calcular_total())

