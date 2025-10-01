class Empleado:
    def __init__(self):
        # Constructor: pide datos por teclado
        self.nombre = input("Ingrese el nombre del empleado: ")
        self.sueldo = float(input("Ingrese el sueldo del empleado: "))
        self.depersd = input("Ingrese el departamento donde trabaja: ")
        self.fecha_ingreso = input("Ingrese la fecha de ingreso (dd/mm/aaaa): ")

    def imprimir_datos(self):
        print("\n--- DATOS DEL EMPLEADO ---")
        print(f"Nombre: {self.nombre}")
        print(f"Sueldo: {self.sueldo}")
        print(f"Departamento: {self.depersd}")
        print(f"Fecha de ingreso: {self.fecha_ingreso}")

    def verificar_impuestos(self):
        if self.sueldo > 3000:
            print(f"{self.nombre} debe pagar impuestos 💸")
        else:
            print(f"{self.nombre} no paga impuestos ✅")


# Programa principal
empleado1 = Empleado()
empleado1.imprimir_datos()
empleado1.verificar_impuestos()
