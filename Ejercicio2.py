""" * Escribe una función que reciba dos palabras (String) y retorne
 * verdadero o falso (Bool) según sean o no anagramas.
 * - Un Anagrama consiste en formar una palabra reordenando TODAS
 *   las letras de otra palabra inicial.
 * - NO hace falta comprobar que ambas palabras existan.
 * - Dos palabras exactamente iguales no son anagrama. """
 
def Anagrama(anagrama1, anagrama2):
    
    if(anagrama1 == anagrama2 or len(anagrama1) != len(anagrama2)):
        return False
    
    anagrama1.lower() # lo deja todo en minusculas la contra parte es .upper()
    anagrama2.lower()
    
    if(sorted(anagrama1) == sorted(anagrama2)): #sorted() ademas de ordenar numeros tambien ordena letras 
        return True
    
print("Ingrese dos palabras")
a = input("Palabra 1: ")    
b = input("Palabra 2: ")

print(Anagrama(a,b))