import random
from datetime import datetime, timedelta


class Persona:
    def __init__(self, edad, fecha_nacimiento):
        self.edad = edad
        self.fecha_nacimiento = fecha_nacimiento


class Dependiente(Persona):
    def __init__(self, edad, fecha_nacimiento, estudia):
        super().__init__(edad, fecha_nacimiento)
        self.estudia = estudia


class Trabajador(Persona):
    def __init__(self, edad, antiguedad, salario, dependientes):
        fecha_nacimiento = datetime.now() - timedelta(days=edad * 365)
        super().__init__(edad, fecha_nacimiento)
        self.antiguedad = antiguedad
        self.salario = salario
        self.dependientes = dependientes

    def calcular_bono(self):
        # Bono base por antigüedad
        if self.antiguedad < 5:
            bono = 0.10 * self.salario
        elif self.antiguedad < 10:
            bono = 0.15 * self.salario
        elif self.antiguedad < 15:
            bono = 0.25 * self.salario
        else:
            bono = 0.50 * self.salario

        # Incrementos por dependientes
        for dep in self.dependientes:
            bono += 0.02 * self.salario
            if dep.estudia:
                bono += 0.01 * self.salario
        return bono


def simular_trabajadores(n):
    trabajadores = []
    for _ in range(n):
        edad = random.randint(21, 65)
        antiguedad = random.randint(1, 30)
        salario = random.randint(200000, 600000)  # Salario en pesos argentinos
        num_dependientes = random.randint(0, 4)  # Número de dependientes maximo 4
        dependientes = [] # Lista de dependientes
        for _ in range(num_dependientes):
            dep_edad = random.randint(1, 25)
            fecha_nac = datetime.now() - timedelta(days=dep_edad * 365)
            estudia = random.choice([True, False])
            dependientes.append(Dependiente(dep_edad, fecha_nac, estudia))
        trabajadores.append(Trabajador(edad, antiguedad, salario, dependientes))
    return trabajadores


def calcular_pago_total(trabajadores):
    total = 0
    for trabajador in trabajadores:
        total += trabajador.calcular_bono() * 3  # Tres meses
    return total


# Simulación
n = 100  # Número de trabajadores
trabajadores = simular_trabajadores(n)
total_pagar = calcular_pago_total(trabajadores)
print(f"El monto total a pagar al finalizar el tercer mes es de: ${total_pagar:,.2f} pesos argentinos")
