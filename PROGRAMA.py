def calcular_descuento():
    precio_base = 50
    cantidad = int(input("Ingrese la cantidad de licencias: "))
    
    if cantidad >= 5:
        descuento = 0.30
    elif cantidad >= 3:
        descuento = 0.20
    else:
        descuento = 0
    
    total = cantidad * precio_base * (1 - descuento)
    print(f"\nTotal a pagar: ${total:.2f}")
    print(f"(Descuento aplicado: {descuento*100:.0f}%)\n")

def calcular_volumen():
    PI = 3.1416
    radio = float(input("Ingrese el radio de la esfera: "))
    volumen = (4/3) * PI * (radio**3)
    print(f"\nVolumen de la esfera: {volumen:.2f}\n")

def main():
    while True:
        print("\n" + "="*50)
        print("FÁBRICA DE SOFTWARE MyPro")
        print("="*50)
        print("1. Calcular descuento en compras de software")
        print("2. Calcular volumen de una esfera")
        print("3. Salir")
        print("="*50)
        
        opcion = input("\nSeleccione una opción (1-3): ")
        
        if opcion == "1":
            calcular_descuento()
        elif opcion == "2":
            calcular_volumen()
        elif opcion == "3":
            print("\nGracias por usar nuestro sistema ¡Hasta pronto!")
            break
        else:
            print("\n Error: Por favor ingrese solo 1, 2 o 3\n")

if __name__ == "__main__":
    main()
