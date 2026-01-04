import random
n = random.randint(1,10)
# print(n)
a=-1

guesses = 0
while(a!= n):
    guesses += 1
    a = int(input("guess the number :"))
    if(a>n):
        print("enter lower no. :")
    if(a<n):
        print("enter greater no.")
    if(a==n):
        print("you got it")
    
print("you got it in" , guesses , "times")  