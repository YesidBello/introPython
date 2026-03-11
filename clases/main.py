
"""
Ejemplo de login del diagrama de flujo V1
"""
USERNAME = 'admin'
PASSWORD = 'admin123'

attempts = 0

user = input('Ingresa su nombre de usuario: ')
clave = input("Ingrese su password :")


if clave == PASSWORD and user == USERNAME:
    print('Bienvenido al sistema')
else:
    attempts += 1
    while attempts < 3:
        print('Los datos ingresados son incorrectos. Intentelo nuevamenete')

        user = input('Ingresa su nombre de usuario: ')
        clave = input("Ingrese su password :")

        if clave == PASSWORD and user == USERNAME:
            attempts = 0
            print(f'Bienvenido al sistema {user}')
            break

        attempts = attempts + 1

    else:
        print("su cuenta ha sido bloqueada")
