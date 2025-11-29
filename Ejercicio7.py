palabra = input("Ingrese una palabra: ")
n = len(palabra)
palabra2 = ""
for i in range(len(palabra)):
    #print(palabra[i])
    palabra2 = palabra2 + palabra[n - i - 1]
    
print("La palabra invertida es: ", palabra2)    