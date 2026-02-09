def hello():  # def XXXX():
    print("Hello!!")
    pass   # does not return anything, just operates

hello()
hello()

def temperature(temp):
    if temp > 25:
        print("it's relly hot!!")
    else:
        print("It's not so hot")


temperature(26)

def sayhello_name(name, last_name):
    print("Hello "+name+"!!")
    print(f"Hello {name} {last_name}!!!!") # other way, no concatenate

sayhello_name("David", "Gomez")
sayhello_name(name="David", last_name="Gomez") # same --> good practices

def return_square(number):
    sq_number=number*number
    return sq_number

cuadrado=return_square(11)
""" be aware of local and global variables: internal /local var defined inside a function won't be available outside it
i.e, if I don't return sq_number value
BUT global - def in main, outside functs, CAN be available inside functs"""

def sum_numbers(a,b):
    c=a+b
    d=a*b
    return c, d

sum_numb,prod_numb=sum_numbers(a=5,b=8)

print(sum_numb) 
print(prod_numb)
#print(f"the sum of numbers {a} and {b} is {sum_numb}")