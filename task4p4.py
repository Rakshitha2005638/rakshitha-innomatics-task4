def calculate_fare(distance, peak):
    base_fare = 50
    fare = base_fare + (distance * 12)
    
    if peak.lower() == "yes":
        fare += fare * 0.25
    
    return fare


while True:
    try:
        km = float(input("Enter distance in km: "))
        peak_hour = input("Is it peak hour? (yes/no): ")
        
        total_fare = calculate_fare(km, peak_hour)
        print("Total Fare: ₹", total_fare)
        
        retry = input("Do you want to calculate again? (yes/no): ")
        if retry.lower() != "yes":
            break
    except ValueError:
        print("Please enter valid input.")
