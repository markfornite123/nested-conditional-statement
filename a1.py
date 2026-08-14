# custom ride builder 
# File : ride_builder.py
# Lesson: SPCM2L1 - Nested conditional statement (Jr)

print("=========================================")
print("     Welcome to the ride builder         ")
print("=========================================")
print()

print("step 1: pick your vehicle")
print("  1 - Bike")
print("  2 - car")
print()

choice = int(input("Enter  (1 or 2): "))
print()

if choice == 1:
    # Nested if-else - runs only when choice is 1
    print("Step 2: Piick your bike type")
    print("  1 - scooty")
    print("  2 - Mountian bike")
    print()

    bike_type = int(input("Enter (1 or 2): "))
    print()
    if bike_type == 1:
        print("You picked : scooty")
        print("top speed  : 80 km")
        print("Best for  : City roads")
    else:
        print("You picked : Mountian bike")
        print("top speed  : 40 km")
        print("Best for  : Off-road trails")

elif choice == 2:
    print("Step 2: Pick your car type")
    print("  1 - bmw")
    print("  2 - Sedan")
    print()

    car_type = int(input("Enter (1 or 2): "))
    print()

    if car_type == 1:
        print("You picked : bmw")
        print("Seats   : 4 passengers")
        print("Best for : Stun driving")
    else:
        print("You picked : Sedan")
        print("Seats   : 5 passengers")
        print("Best for : Family trips")

else:
    print("That was not a valid choice.")
    print("Please enter 1 for Bike or 2 for car.")

print()
print("=========================================")
print("    your custom ride is ready!           ")
print("Enjoy the journey!                       ")
print("=========================================")