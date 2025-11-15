n=1
l=0
suma= n+n
for i in range(1,10):
    n=n+1
    if n%2==0:
        l=l+1
    else:
        n=n+1
        suma=suma+n
    print(suma)