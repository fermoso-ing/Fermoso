def calculadora_basica():
    while True:
        try:
            num1 = float(input("Ingrese el primer número: "))
            operador = input("Ingrese el operador (+, -, *, /): ")
            num2 = float(input("Ingrese el segundo número: "))

#holaaa mundo
            if operador == '+':
                print(f"El resultado es: {num1 + num2}")
            elif operador == '-':
                print(f"El resultado es: {num1 - num2}")
            elif operador == '*':
                print(f"El resultado es: {num1 * num2}")
            elif operador == '/':
                if num2 != 0:
                    print(f"El resultado es: {num1 / num2}")
                else:
                    print("Error: No se puede dividir por cero.")
            else:
                print("Operador no válido. Intente de nuevo.")
        except ValueError:
            print("Entrada no válida. Por favor, ingrese solo números.")
        
        continuar = input("¿Quiere hacer otro cálculo? (s/n): ").lower()
        if continuar != 's':
            break

def login():
    usuario_correcto = "admin"
    contrasena_correcta = "1234"
    
    intentos = 3
    while intentos > 0:
        usuario = input("Ingrese su usuario: ")
        contrasena = input("Ingrese su contraseña: ")

        if usuario == usuario_correcto and contrasena == contrasena_correcta:
            print("¡Inicio de sesión exitoso!")
            calculadora_basica()
            return
        else:
            intentos -= 1
            if intentos > 0:
                print(f"Usuario o contraseña incorrectos. Le quedan {intentos} intentos.")
            else:
                print("Ha excedido el número de intentos. El programa se cerrará.")

if __name__ == "__main__":
    login()