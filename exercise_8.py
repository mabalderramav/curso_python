from datetime import datetime
import sys

class Vehiculo:
    def __init__(self, marca, modelo, anio, placa, tipo, estado="disponible"):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.placa = placa
        self.tipo = tipo
        self.estado = estado

    def mostrar_info(self):
        return (f"Marca: {self.marca}, Modelo: {self.modelo}, Año: {self.anio}, "
                f"Placa: {self.placa}, Tipo: {self.tipo}, Estado: {self.estado}")

    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

class Flota:
    def __init__(self):
        self.vehiculos = {} # Diccionario para almacenar vehículos con la placa como clave

    def agregar_vehiculo(self, vehiculo):
        if vehiculo.placa in self.vehiculos:
            raise ValueError("La placa ya existe en la flota.")
        self.vehiculos[vehiculo.placa] = vehiculo

    def eliminar_vehiculo_por_placa(self, placa):
        # Elimina un vehículo de la flota por su placa
        if placa in self.vehiculos:
            del self.vehiculos[placa]
        else:
            raise KeyError("Vehículo no encontrado.")

    def buscar_vehiculo_por_placa(self, placa):
        return self.vehiculos.get(placa, None)

    def listar_vehiculos_por_tipo(self, tipo):
        return [vehiculo for vehiculo in self.vehiculos.values() if vehiculo.tipo == tipo]

    def listar_vehiculo_por_estado(self, estado):
        return [vehiculo for vehiculo in self.vehiculos.values() if vehiculo.estado == estado]

    def promedio_antiguedad_de_los_vehiculos(self):
        if not self.vehiculos:
            return 0
        anio_actual = datetime.now().year
        total_antiguedad = sum(anio_actual - vehiculo.anio for vehiculo in self.vehiculos.values())
        return total_antiguedad / len(self.vehiculos)

    def vehiculo_mas_antiguo_de_la_flota(self):
        if not self.vehiculos:
            return None
        vehiculo_mas_antiguo = min(self.vehiculos.values(), key=lambda vehiculo: vehiculo.anio)
        return vehiculo_mas_antiguo.marca, vehiculo_mas_antiguo.modelo

    # Actualiza un vehículo por su placa, permitiendo actualizar varios atributos
    # En Python, **kwargs en la definición de una función significa "argumentos de palabra clave".
    # Permite que la función acepte cualquier número de argumentos con nombre (palabra clave) como un diccionario.
    # Por ejemplo, si se llama a actualizar_vehiculo(placa, marca="Toyota", modelo="Corolla"),
    # dentro de la función, kwargs será {"marca": "Toyota", "modelo": "Corolla"}.
    # Esto es útil para pasar un número variable de parámetros con nombre a una función.
    def actualizar_vehiculo(self, placa, **kwargs):
        vehiculo = self.vehiculos.get(placa)
        if not vehiculo:
            raise KeyError("Vehículo no encontrado.")
        for key, value in kwargs.items():
            if hasattr(vehiculo, key):
                setattr(vehiculo, key, value)

    def contar_vehiculo_por_tipo(self):
        conteo = {} # Diccionario para contar vehículos por tipo
        for v in self.vehiculos.values():
            conteo[v.tipo] = conteo.get(v.tipo, 0) + 1
        return conteo

def menu():
    flota = Flota()
    while True:
        print("\n--- Gestión de flotas de vehículos ---")
        print("1. Agregar vehiculo")
        print("2. Actualizar vehículo")
        print("3. Eliminar vehiculo")
        print("4. Buscar vehiculo por placa")
        print("5. Listar todos los vehículos de un tipo específico")
        print("6. Listar vehículos por estado")
        print("7. Mostrar promedio de antigüedad de vehículos")
        print("8. Mostrar vehículo más antiguo")
        print("9. Contar vehículos por tipo")
        print("0. Salir")
        choice = input("Elija una opción: ")

        if choice == "1":
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            anio = int(input("Anio: "))
            placa = input("Placa: ")
            tipo = input("Tipo: ")
            estado = input("Statado (Por defecto es: 'disponible'): ") or "disponible"
            try:
                vehiculo = Vehiculo(marca, modelo, anio, placa, tipo, estado)
                flota.agregar_vehiculo(vehiculo)
                print("Vehiculo agregado.")
            except ValueError as e:
                print(e)
        elif choice == "2":
            placa = input("Placa del vehículo a actualizar: ")
            vehiculo = flota.buscar_vehiculo_por_placa(placa)
            if not vehiculo:
                print("Vehículo no encontrado.")
                continue
            print("Deja en blanco los campos que no deseas actualizar.")
            marca = input(f"Marca ({vehiculo.marca}): ") or vehiculo.marca
            modelo = input(f"Modelo ({vehiculo.modelo}): ") or vehiculo.modelo
            try:
                anio = int(input(f"Anio ({vehiculo.anio}): ") or vehiculo.anio)
            except ValueError:
                anio = vehiculo.anio
            tipo = input(f"Tipo ({vehiculo.tipo}): ") or vehiculo.tipo
            estado = input(f"Estado ({vehiculo.estado}): ") or vehiculo.estado
            flota.actualizar_vehiculo(placa, marca=marca, modelo=modelo, anio=anio, tipo=tipo, estado=estado)
            print("Vehículo actualizado.")
        elif choice == "3":
            placa = input("Placa: ")
            try:
                flota.eliminar_vehiculo_por_placa(placa)
                print("Vehiculo eliminado.")
            except KeyError as e:
                print(e)
        elif choice == "4":
            placa = input("Placa: ")
            vehiculo = flota.buscar_vehiculo_por_placa(placa)
            if vehiculo:
                print(vehiculo.mostrar_info())
            else:
                print("Vehículo no encontrado.")
        elif choice == "5":
            tipo = input("Tipo: ")
            lista = flota.listar_vehiculos_por_tipo(tipo)
            for vehiculo in lista:
                print(vehiculo.mostrar_info())
            if not lista:
                print("No hay vehículos de este tipo.")
        elif choice == "6":
            estado = input("Estado: ")
            lista = flota.listar_vehiculo_por_estado(estado)
            for vehiculo in lista:
                print(vehiculo.mostrar_info())
            if not lista:
                print("No hay vehículos en este estado.")
        elif choice == "7":
            print(f"Promedio de antiguedad de los vehiculos es de: {flota.promedio_antiguedad_de_los_vehiculos():.2f} anios")
        elif choice == "8":
            res = flota.vehiculo_mas_antiguo_de_la_flota() # Retorna una tupla con marca y modelo del vehiculo mas antiguo
            if res:
                print(f"Vehiculo mas antiguo: Marca: {res[0]}, Modelo: {res[1]}")
            else:
                print("No hay vehículos en la flota.")
        elif choice == "9":
            conteo = flota.contar_vehiculo_por_tipo()
            for tipo, cantidad in conteo.items():
                print(f"{tipo}: {cantidad}")
        elif choice == "0":
            print("Saliendo del programa...")
            sys.exit()
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    menu()