"""
A continuacion se muestra un generador seguro de contraseñas, el cual genera una
contraseña aleatoria utilizando el modulo secrets, siendo mas seguro que el modulo random
ya que este ultimo no es criptogaficamente seguro.
Ademas se utiliza el modulo string para obtener los caracteres que se pueden utilizar en la contraseña.
"""
import string  #Genera un conjunto de caracteres que se pueden utilizar en la contraseña
import secrets #Genera un numero aleatorio criptograficamente seguro

letra= "ñÑ"                                                                    # Representa las letras ñ y Ñ, ya que no estan incluidas en el modulo string
letras_delabecedario= string.ascii_letters                                     # Representa todas las letras del alfabeto en mayusculas y minusculas
digitos= string.digits                                                         # Representa todos los digitos del 0 al 9
caracteres_especiales= string.punctuation                                      # Representa todos los caracteres especiales como !, @, #, $, %, ^, &, *, (, ), _, +, etc.

def generar_contrasena(longitud):                       
    """
    Genera una contraseña aleatoria de la longitud especificada por el usuario.
    La contraseña contiene letras mayúsculas, minúsculas, dígitos y caracteres especiales.
    """
    caracteres = letras_delabecedario + digitos + caracteres_especiales + letra
    contrasena = ""                                                             # Almacena aquí la contraseña que se irá formando
    for _ in range(longitud):                                                   # Itera la cantidad de veces especificada por la longitud de la contraseña
            contrasena += secrets.choice(caracteres)                            # Selecciona un caracter aleatorio de la lista de caracteres
    return contrasena

longitud = int(input("Caracteres : "))                                          # Solicita al usuario la longitud de la contraseña

if longitud < 8:                                                                #Si la longitud cumple el requisito, se asigna el valor verdadero y se imprime la contraseña
    print("La longitud mínima es 8 caracteres.")                                #Si no cumple con el requisito, se imprime, la longitud minima es 8 caracteres
    while longitud < 8:                                                         #Sirve para repetir la solicitud de longitud mientras el usuario introduzca un número menor que 8.
        longitud = int(input("Vuelve a ingresar la longitud (mínimo 8): "))

print("Contraseña generada:", generar_contrasena(longitud))
   
