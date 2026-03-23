medical_cause=input("did you have a medical cause?(Y/N)").strip().upper()

attendance=int(input("enter student percentage attendance"))

if medical_cause=="Y":
    print("you are allowed")
    
else: 
    if attendance >=75:
        print("\n you are allowed")

    else:
        print("you are not allowed")

