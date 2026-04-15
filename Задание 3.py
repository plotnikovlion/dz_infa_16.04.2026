f=open(r"C:\Users\plotn\Downloads\Файл 3.txt")
a=[int(i) for i in f]
k=0
b=[]
for i in range(len(a)-1):
    if a[i]%55==min(a) or a[i+1]%55==min(a):
        k+=1
        b.append(a[i]+a[i+1])
print(k,min(b))
