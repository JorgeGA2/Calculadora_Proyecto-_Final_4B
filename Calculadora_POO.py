
class Calculadora:
    def __init__(self):
        self._valores = []          # Lista flexible para multiples valores
        self._historial = []        # Registro de operaciones realizadas

    # ------------------ Métodos de gestion ------------------
    def agregar_valores(self, lista_numeros):
        """Agrega una lista de numeros a la calculadora."""
        if all(isinstance(x, (int, float)) for x in lista_numeros):
            self._valores = lista_numeros
        else:
            raise ValueError("Todos los elementos deben ser numericos.")

    def ver_historial(self):
        """Muestra el historial de operaciones realizadas."""
        if not self._historial:
            print("No hay operaciones registradas.")
        else:
            print("\n--- HISTORIAL DE OPERACIONES ---")
            for op in self._historial:
                print(op)

    def agregar_a_historial(self, operacion):
        """Agrega una operacion al historial."""
        self._historial.append(operacion)

    # ------------------ Operaciones básicas ------------------
    def sumar(self):
        resultado = sum(self._valores)
        self.agregar_a_historial(f"Suma de {self._valores} = {resultado}")
        return resultado

    def restar(self):
        if not self._valores:
            return 0
        resultado = self._valores[0]
        for num in self._valores[1:]:
            resultado -= num
        self.agregar_a_historial(f"Resta de {self._valores} = {resultado}")
        return resultado

    def multiplicar(self):
        resultado = 1
        for num in self._valores:
            resultado *= num
        self.agregar_a_historial(f"Multiplicacion de {self._valores} = {resultado}")
        return resultado

    def dividir(self):
        if 0 in self._valores[1:]:
            return "Error: No se puede dividir entre cero."
        resultado = self._valores[0]
        for num in self._valores[1:]:
            resultado /= num
        self.agregar_a_historial(f"Division de {self._valores} = {resultado}")
        return resultado

    def potencia(self):
        """Eleva el primer numero a la potencia del segundo."""
        if len(self._valores) < 2:
            return "Error: se necesitan al menos dos numeros para la potencia."
        resultado = self._valores[0] ** self._valores[1]
        self.agregar_a_historial(f"Potencia de {self._valores[0]} ^ {self._valores[1]} = {resultado}")
        return resultado
