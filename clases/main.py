
"""
Ejemplo de login del diagrama de flujo V2
"""
USERNAME = 'admin'
PASSWORD = 'admin1234'

attempts = 0

def validar_password( password : str) -> bool:
    """Funcion para validar la longitud del password"""
    if len(password) >= 8:
        return True
    return False

user = input('Ingresa su nombre de usuario: ')
clave = input("Ingrese su password :")

if validar_password(clave):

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
else:
    print('No se puede iniciar el proyecto porque la contraseña tiene menos de 8 cacarcteres. vuelva a ejecutar')