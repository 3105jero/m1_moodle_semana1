print("nombre del producto: ")
#pedirle el nombre del producto
nombre=input()
print("digite el valor del producto: ")
#pedir un valor numerico (puede tener decimales)
valor=float(input())
while valor<=0.0:
    print("error")
    print("digite el valor del producto: ")
    valor=float(input())

    
print("digite la cantidad del producto: ")
#pedir valor del producto (entero)
cantidad=int(input())
while(cantidad<=0):
    print("cantidad no valido")
    print("digite la cantidad del producto: ")
    cantidad=int(input())

#ecuasion numerica para sacar el valor total a pagar
valor_total=valor*cantidad
#mostrarle al cliente su valor, y porque tiene el valor que tiene al comprar ese producto
print("el producto "+nombre+" tiene un valor de "+str(valor)+" y compraste "+str(cantidad)+" el valor total a pagar es "+str(valor_total))