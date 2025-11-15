#tabla del 5 con ciclo for

num= 1
for i in range(9):
    num +=1
n = 5 * num
tabla = 1
print("Tabla del cinco con numeros pares")
for n in range(10):
    if(n % 2 == 0):
        print("5x",n,"=",tabla*num)
        tabla += 1

