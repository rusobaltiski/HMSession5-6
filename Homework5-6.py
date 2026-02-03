#Gross to Net Salary
try:
    gross =input("give the gross salary:")
    gross = float(gross)
    children =input("Give the number of children:")
    children =int(children)

except ValueError:
    print("give correct numeric values")

else:
    #base tax rate

    if gross < 1000:
         taxrate=0.10
    elif gross < 2000:
         taxrate = 0.12
    elif gross < 4000:
         taxrate = 0.14
    else:
        taxrate=0.18

#Tax reduction per child
if gross <2000:
    taxrate=taxrate-( children *0.01)
else:taxrate=taxrate -( children *0.005)

#Prevent negative tax
if taxrate < 0:
    taxrate=0

#Compute net salary
taxamount=gross*taxrate
net=gross-taxamount
print("net salary is", net )
