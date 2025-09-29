#building a feature rich calculator in python
print ("Choose an operator (1-5):")
print ("1. add (+)")
print ("2. subtract (-)")
print ("3. multiply(*)")
print ("4. divide (/)")
print ("5. exit loop")

while True:      
    numb1 = float(input("Enter the first number:"))
    numb2 = float(input("Enter the second number:"))
    option = int(input("Choose an operator (1-5):" ))
    
    if option == 1:
        print("result:\t", numb1 + numb2)
    elif option == 2:
        print("result:\t", numb1 - numb2)
    elif option == 3:
        print("result:\t", numb1 * numb2)
    elif option == 4:
        if numb2 == 0:
            print ("invalid")
        elif numb2 != 0:
            print("result:\t", numb1 / numb2)
    if option == 5:
        print("exiting loop")
        break   
        
            











