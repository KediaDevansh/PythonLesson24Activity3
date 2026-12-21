a = 3000
for i in range(1,a+1):
    c=0
    r=0
    temp = i
    for j in range(1,temp+1):
        if temp%j==0:
            c+=1
    if c==2:
        while temp>0:
            r = r*10 + (temp%10)
            temp//=10
        if r==i:
            print(i)
            
