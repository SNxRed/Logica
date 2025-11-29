"""* Escribe un programa que imprima los 50 primeros números de la sucesión
 * de Fibonacci empezando en 0.
 * - La serie Fibonacci se compone por una sucesión de números en
 *   la que el siguiente siempre es la suma de los dos anteriores.
 *   0, 1, 1, 2, 3, 5, 8, 13..."""
 
def fibonacci(n): #forma recurciba no eficiente 
    
    if(n == 0):
        return 0
    elif(n == 1):
        return 1
    else:
         return fibonacci(n - 1) + fibonacci(n - 2)          
n0 = 0   
n1= 1   
for i in range(50):
    if(i == 0):
        print(i)
    elif(i == 1):
        print(i)
    else:
        aux = n0 + n1
        print(aux)

        n0 = n1
        n1 = aux     