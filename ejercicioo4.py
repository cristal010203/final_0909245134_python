n=1
l=0
suma= n+n
while n<=29:
    n=n+1
    if n%2==0:
        l=l+1
    else:
        n=n+1
        suma=suma+n
    print(suma)