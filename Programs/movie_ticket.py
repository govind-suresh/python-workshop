def heading(title):
    print("\n" + "*" * 35)
    print(title.center(35))
    print("*" * 35)


# Heading
heading("MOVIE TICKETING SYSTEM")

# User Details
name = input("Enter Your Name: ")

while True:
    phone = input("Enter Your Phone Number: ")

    if phone.isdigit() and len(phone) == 10:
        break
    else:
        print("Invalid Phone Number! Please enter a 10-digit number.")

# Movie Details
movies = {
    "1": {
        "name": "Jana Nayagan",
        "shows": {
            "1": "Morning 5:30 AM",
            "2": "Afternoon 12:30 PM",
            "3": "Evening 5:30 PM",
            "4": "Night 9:30 PM"
        }
    },

    "2": {
        "name": "Spiderman",
        "shows": {
            "1": "Morning 6:30 AM",
            "2": "Afternoon 1:30 PM",
            "3": "Evening 3:30 PM"
        }
    },

    "3": {
        "name": "Dr.Doom",
        "shows": {
            "1": "Morning 4:30 AM",
            "2": "Evening 3:30 PM",
            "3": "Night 9:30 PM",
            "4": "Midnight 12:30 AM"
        }
    }
}

# Movie Selection
heading("MOVIE LIST")

while True:

    for key, value in movies.items():
        print(f"{key}. {value['name']}")

    choice = input("\nEnter your choice (1-3): ")

    if choice in movies:
        movie = movies[choice]["name"]
        timings = movies[choice]["shows"]
        break
    else:
        print("Invalid Movie Choice! Try Again.")

# Show Selection
print("\nShow Timings")

for key, value in timings.items():
    print(f"{key}. {value}")

while True:

    show_choice = input("\nEnter Show Timing Number: ")

    if show_choice in timings:
        show = timings[show_choice]
        break
    else:
        print("Invalid Show Timing!")

# Seat Prices
seat_prices = {
    "1": ("Gold", 400),
    "2": ("Silver", 250),
    "3": ("Platinum", 500)
}

# Seat Selection
heading("SEAT TYPE")

while True:

    print("1. Gold")
    print("2. Silver")
    print("3. Platinum")

    seat_choice = input("\nEnter Seat Type (1-3): ")

    if seat_choice not in seat_prices:
        print("Invalid Seat Choice!")
        continue

    try:
        seats = int(input("Enter Number of Seats: "))

        if seats <= 0:
            print("Seats should be greater than zero.")
            continue

    except ValueError:
        print("Please Enter a Valid Number.")
        continue

    seat_type = seat_prices[seat_choice][0]
    price = seat_prices[seat_choice][1]
    cost = price * seats
    break

# Final Ticket
heading("BOOKING CONFIRMED")

print(f"Name           : {name}")
print(f"Phone          : {phone}")
print(f"Movie          : {movie}")
print(f"Show Timing    : {show}")
print(f"Seat Type      : {seat_type}")
print(f"No. of Seats   : {seats}")
print(f"Price Per Seat : ₹{price}")
print(f"Total Amount   : ₹{cost}")

print("\nThank You For Booking!")
print("Enjoy Your Movie!")
print("*" * 35)