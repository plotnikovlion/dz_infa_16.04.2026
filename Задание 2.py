f=open(r"C:\Users\plotn\Downloads\Файл 2.txt")
a=[int(i) for i in f]
k=0
b=[]
mmax=-999999
for i in range(len(a)):
    if abs(a[i])%100==80 and a[i]>mmax:
        mmax=a[i]
for i in range(1,len(a)-1):
    if (1000<=abs(a[i-1])<=9999) or (1000<=abs(a[i])<=9999) or (1000<=abs(a[i+1])<=9999):
        if (a[i-1]+a[i]+a[i+1]>=mmax):
            k+=1
            b.append(a[i-1]+a[i]+a[i+1])
print(k,min(b))
