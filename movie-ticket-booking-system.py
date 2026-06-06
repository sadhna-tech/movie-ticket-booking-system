movies = {
    "Anyone But You": 220,
    "The Idea of You": 250,
    "Love, Rosie": 180,
    "To All the Boys I've Loved Before": 200
}

print("===== MOVIES AVAILABLE =====")

for movie, price in movies.items():
    print(f"{movie}: Rs.{price}")

movie_name = input("\nEnter movie name: ")

if movie_name in movies:
    tickets = int(input("Enter number of tickets: "))

    total = movies[movie_name] * tickets

    print("\n===== BOOKING DETAILS =====")
    print("Movie:", movie_name)
    print("Tickets:", tickets)
    print("Total Amount: Rs.", total)
    print("Booking Successful!")
else:
    print("Movie not available.")