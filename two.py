a,b,c = map(int, input().split())

x = a-1
y = abs(c-b) + (c-1)

if(x==y):
    print(3)
elif (x>y):
    print(2)
else:
    print(1)
