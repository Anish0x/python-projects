num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))



while True:
   try:
       choice = int(input("what you want to do ? 1. Addition 2. subtraction 3. multiplication 4. divide (Choose number 1-4) "))
       
       if choice < 1 or choice > 4:
           print("Choose number between 1 and 4")
       else:
         break    
   except ValueError:
       print("Please put integer only") 
       
       
if choice == 1:
    print("addition of your chosen number is ",num1+num2)

elif choice == 2:
    print ("subtraction of your chosen number is ", num1 - num2)   

elif choice == 3:
    print ("Multiplicatoin of your chosen number is ", num1 * num2)    

elif choice == 4:
    print("Division of your chosen number is ", num1 / num2)    

else:
    print("enter valid value")    
 
    
     
     
         