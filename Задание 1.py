f=open(r"C:\Users\plotn\Downloads\Файл 1.txt")
a=[int(i) for i in f]
k=0
b=[]
for i in range(len(a)-1):
    if a[i]%7==0 and a[i+1]%7==0:
        k+=1
        b.append(a[i]+a[i+1])
print(k,min(b))
