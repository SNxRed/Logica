"""  * Escribe un programa que se encargue de comprobar si un número es o no primo.
 * Hecho esto, imprime los números primos entre 1 y 100. """
 
def primo(a):
  
    if(a%2==0):
        print("no es primo")
    elif(a%a==0 and a%1==0):
        print("Si es primo")    

a = int(input("Ingrese el numero"))      

primo(a)