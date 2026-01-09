distance = 16

if distance < 3:
    mode_of_Trans = "Walk"
elif distance <= 15:
    mode_of_Trans = "Bike"
elif distance > 15:
    mode_of_Trans = "Car"

print("AI recommends you the transport of:", mode_of_Trans)