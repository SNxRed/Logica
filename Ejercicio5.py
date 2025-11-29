"""* Crea una única función (importante que sólo sea una) que sea capaz
 * de calcular y retornar el área de un polígono.
 * - La función recibirá por parámetro sólo UN polígono a la vez.
 * - Los polígonos soportados serán Triángulo, Cuadrado y Rectángulo.
 * - Imprime el cálculo del área de un polígono de cada tipo."""
 
def calcular_area(tipo_poligono):
    
    if(tipo_poligono == "triangulo"):
        base = float(input("Ingrese la base del trinagulo"))
        altura=float(input("ingrese la altura del triangulo"))
        area = (base * altura)/2
        return area
    elif(tipo_poligono == "cuadrado"):
        lado = float(input("Ingrese el lado del cuadrado"))
        area = lado * lado
        return area
    elif(tipo_poligono == "rectangulo"):
        base = float(input("Ingrese la base del rectangulo"))
        altura=float(input("ingrese la altura del rectangulo"))
        area = base * altura
        return area
    else:
        return "Poligono no soportado"
    
poligono = input("Ingrese el tipo de poligono").lower()
area = calcular_area(poligono)
print("El area del poligono es :", area)    