print("Welcome To Google")

while True:
    
    name=input("Enter your name: ")
    password=input("Enter your password: ")
    if name=="sharafat" and password=="hassan123":
        print("Welcome, admin!")



        a=input("Do you want to continue? (yes/no): ")
        if a.lower()=="yes":
            print("")
        
        else:
            print("Thank you for visiting Google. Goodbye!")

    
    else:  
        print("Invalid credentials. Access denied.")
