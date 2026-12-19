# Prime factor with exponent
a = int(input())
i = 2
c = 0
while a > 1:
    if a % i == 0:
        c = c + 1
        a = a // i
    else:
        if c > 0:
            print(i, c)
        c = 0
        i = i + 1
if c > 0:
    print(i, c)
    

  
