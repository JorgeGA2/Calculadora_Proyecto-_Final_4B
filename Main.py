
from Calculadora_POO import Calculadora

def interpretar_expresion(expresion):
    """Interpreta una expresion matematica con multiples valores y operadores."""
    for operador in ['+', '-', '*', '/', '^']:
        if operador in expresion:
            partes = expresion.split(operador)
            try:
                valores = [float(p.strip()) for p in partes]
                return valores, operador
            except ValueError:
                return None, None
    return None, None


def main():
    calc = Calculadora()
    print("***** Calculadora con potencias ***")
    print("Soporta operaciones con multiples valores (+, -, *, /, ^)")
    print("Escribe 'salir' para terminar o 'historial' para ver operaciones anteriores.\n")

    operaciones = {
        '+': calc.sumar,
        '-': calc.restar,
        '*': calc.multiplicar,
        '/': calc.dividir,
        '^': calc.potencia
    }

    while True:
        entrada = input("Ingresa la operación (ejemplo: 2 + 3 + 4): ")

        if entrada.lower().strip() == "salir":
            print("Saliendo del programa...")
            break

        if entrada.lower().strip() == "historial":
            calc.ver_historial()
            continue

        valores, operador = interpretar_expresion(entrada)
        if not valores or operador not in operaciones:
            print("Expresión no valida. Usa formato: numero operador numero (ej. 5 + 5)\n")
            continue

        calc.agregar_valores(valores)
        resultado = operaciones[operador]()  # Ejecuta la operacion correspondiente
        print(f"Resultado: {resultado}\n")


if __name__ == "__main__":
    main()
