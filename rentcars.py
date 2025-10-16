class voxxytours:
    def __init__(self, vehicle):
        self.vehicle = vehicle  

    def Showvehicle(self):
        print("Total vehicles available:", self.vehicle)

    def rentvehicle(self, quantity):
        if quantity <= 0:
            print("Please enter a positive value.")
        elif quantity > self.vehicle:
            print("Sorry, only", self.vehicle, "vehicles available.")
        else:
            self.vehicle -= quantity
            print("Total Price:", quantity * 10)
            print("Vehicles remaining:", self.vehicle)


# Driver code
obj = voxxytours(30)  

while True:
    print("\n1 -> Display stock\n2 -> Rent a vehicle\n3 -> Exit")
    user_input = int(input("Enter your choice: "))

    if user_input == 1:
        obj.Showvehicle()
    elif user_input == 2:
        n = int(input("Enter number of vehicles to rent: "))
        obj.rentvehicle(n)
    elif user_input == 3:
        print("Thank you for visiting Voxxy Tours!")
        break
    else:
        print("Invalid choice! Please try again.")
