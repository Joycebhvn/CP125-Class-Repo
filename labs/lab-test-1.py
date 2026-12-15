#Name: Joyce Beauhavan Tudus
#Problem description: User log in to an ATM using a PIN

def login(correct_PIN):
    for i in range (3):
        pin = int(input("Enter PIN: "))
        if pin == correct_PIN:
            print ("Access granted")
            return
        else:
            print ("Wrong PIN")
    print ("Account locked")

correct_PIN = login("1234")