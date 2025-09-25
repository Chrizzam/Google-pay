contacts = [
    "Name: John", 
    "Name: Mary", 
    "Name: Alex", 
]

user1 = input("Enter your 4 digit pin: ")

while not (user1.isdigit() and len(user1) == 4):
    
    print("Enter a valid 4-digit PIN!")
    
    user1 = input("Enter your 4 digit pin: ")


          
balance  = 50000

user2 = input("do yo want to check your blance y/n: ")

if user2 == "y":
          
          print(f"your balance is {balance}") 
          
else:
          print("thank you")  
          
user3 = input("do you want to sent money y/n: ")


if user3 == "y":
          
          choice = input("to who do you want sent money contacts/number : ")
          
          if choice == "contacts":
                    for c in contacts:
                              print(c)
                              
                    name = input("enter the name")
                     
                    for n in contacts:
                              if name in n:
                                        print(n) 
                    
                    while True:
                        check = int(input("how much money do u want to send: "))

                        if check > balance:
                               
                            print("insufficient balance, please enter a smaller amount")
                        
                        else:
                            print("transaction is successful")
                            balance -= check
                            break
                            
          if choice == "number":
              
              while True:
                  
                  phone = input("enter a mobile number: ")
                  
                  if phone.isdigit() and len(phone) == 10:
                      
                      print(f"Phone number {phone} ")

           
                      while True:
                          check = int(input("how much money do u want to send: "))
                          if check > balance:
                              
                              print("insufficient balance, please enter a smaller amount")
                          else:
                              
                              print("transaction is successful")
                              balance -= check
                              break   

                      break   
                  
                  else:
                      print("Invalid number! Please enter a 10-digit mobile number.")

  
else:
    print("thank")
    
print(f" Your remaining balance is: {balance}")      
    
        
                              
                                        
                                                  
                    
          
                              
          
        
                                                       
          

          