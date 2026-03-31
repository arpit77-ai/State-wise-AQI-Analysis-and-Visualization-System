import matplotlib.pyplot as plt
print("State-wise AQI Analysis and Visualization System”)
# Data set
aqi_data = {
    "Uttar Pradesh": [180, 170, 160, 140, 120, 100, 90, 95, 110, 140, 160, 175],
    "Bihar": [190, 180, 170, 150, 130, 110, 100, 105, 120, 150, 170, 185],
    "Maharashtra": [120, 110, 100, 90, 80, 70, 60, 65, 75, 90, 100, 115],
    "West Bengal": [160, 150, 140, 120, 100, 90, 80, 85, 95, 120, 140, 155],
    "Madhya Pradesh": [140, 130, 120, 100, 90, 80, 70, 75, 85, 110, 130, 145],
    "Rajasthan": [170, 160, 150, 130, 110, 90, 80, 85, 100, 130, 150, 165],
    "Tamil Nadu": [90, 85, 80, 75, 70, 65, 60, 62, 68, 75, 80, 88],
    "Gujarat": [130, 120, 110, 100, 90, 80, 70, 75, 85, 100, 110, 125],
    "Karnataka": [100, 95, 90, 85, 80, 75, 70, 72, 78, 85, 90, 98],
    "Delhi": [250, 240, 230, 200, 180, 150, 130, 140, 180, 220, 240, 260]
}

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

print("\nAvailable States:")
for state in aqi_data.keys():
    print("-", state)

state_name = input("\nEnter the state name: ")

if state_name in aqi_data:
    plt.figure()
    plt.plot(months, aqi_data[state_name], marker='o')
    plt.title(f"Monthly AQI Data - {state_name}")
    plt.xlabel("Months")
    plt.ylabel("AQI")
    plt.grid()
    plt.show()
else:
    print("Invalid state name!")


choice = input("\nDo you want to compare any two states? (yes/no): ").lower()

if choice == "yes":
    print("\nAvailable States:")
    for state in aqi_data.keys():
        print("-", state)

    state1 = input("\nEnter first state: ")
    state2 = input("Enter second state: ")

    if state1 in aqi_data and state2 in aqi_data:
        plt.figure()
        plt.plot(months, aqi_data[state1], marker='o', label=state1)
        plt.plot(months, aqi_data[state2], marker='o', label=state2)
        plt.title(f"AQI Comparison: {state1} vs {state2}")
        plt.xlabel("Months")
        plt.ylabel("AQI")
        plt.legend()
        plt.grid()
        plt.show()
    else:
        print("Invalid state names!")

print("Thank you")
