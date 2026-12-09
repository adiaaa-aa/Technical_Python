n=int(input("Balance amt:"))
            
c100=n//100
n100=n%100

c50=n100//50
n50=n100%50

c20=n50//20
n20=n50%20

c10=n20//10
n10=n20 % 10

c5=n10//5
n5=n10%5

c2=n5//2
n2=n5%2

c1=n2//1


print(c100+c50+c20+c10+c5+c2+c1)