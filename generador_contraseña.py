"""
A continuacion se muestra un generador seguro de contraseñas, el cual genera una
contraseña aleatoria utilizando el modulo secrets, siendo mas seguro que el modulo random
ya que este ultimo no es criptogaficamente seguro.
Ademas se utiliza el modulo string para obtener los caracteres que se pueden utilizar en la contraseña.
"""
import string  #Genera un conjunto de caracteres que se pueden utilizar en la contraseña
import secrets #Genera un numero aleatorio criptograficamente seguro

letra= "ñÑ"                                            # Representa las letras ñ y Ñ, ya que no estan incluidas en el modulo string
letras_delabecedario= string.ascii_letters             # Representa todas las letras del alfabeto en mayusculas y minusculas
digitos= string.digits                                 # Representa todos los digitos del 0 al 9
caracteres_especiales= string.punctuation              # Representa todos los caracteres especiales como !, @, #, $, %, ^, &, *, (, ), _, +, etc.

def generar_contrasena(longitud):                       
    """
    Genera una contraseña aleatoria de la longitud especificada por el usuario.
    La contraseña contiene letras mayúsculas, minúsculas, dígitos y caracteres especiales.
    """
    caracteres = letras_delabecedario + digitos + caracteres_especiales + letra
    contrasena = ""                                    # Almacena aquí la contraseña que se irá formando