
#Movie Ticket Booking System

#shows = {"DoomsDay": 200 ,"Mayan": 200,"Dune": 200}

bookings = {}
def list_shows():    
    shows = {"DoomsDay": 200 ,"Mayan": 200,"Dune": 200}
    for m, p in shows.items():
        print(m,"price is " ,p)

def calculate_total(price, quantity, discount=0):
    total = price * quantity
    total = total - (total * discount / 100)
    return total

def combo(total, n):
    if n < 2:
        return total
    return combo(total * 0.9, n - 2)

shows = {"DoomsDay": 200 ,"Mayan": 200,"Dune": 200}
bookings = {}
def book_tickets(show_name, number_of_tickets, *seat_numbers):

    if show_name not in shows:
        print("Movie not available")
        return
    if number_of_tickets != len(seat_numbers) or number_of_tickets <= 0:
        print("Invalid seat numbers")
        return
    if show_name not in bookings:
        bookings[show_name] = {}
    for s in seat_numbers:
        if s in bookings[show_name]:
            print("Seat already booked")
            return

    print("1.GPay  2.Credit Card  3.Cash")
    pay = int(input("Enter payment method: "))

    price = shows[show_name]

    if pay == 1:
        total = calculate_total(price, number_of_tickets) + 30
        method = "GPay"

    elif pay == 2:
        total = calculate_total(price, number_of_tickets, 30)
        method = "Card"

    elif pay == 3:
        total = calculate_total(200, number_of_tickets)
        method = "Cash"

    else:
        print("Invalid payment")
        return

    offer = input("Apply combo offer? yes/no: ")

    if offer == "yes":
        total = combo(total, number_of_tickets)

    amt = total / number_of_tickets

    for s in seat_numbers:
        bookings[show_name][s] = [method, amt]

    print("Booking successful")
    print("Seats:", seat_numbers)
    print("Total amount:", round(total, 2))

def view_bookings():
    for m, seats in bookings.items():
        for s, d in seats.items():
            print(m, s, d)

def cancel_booking():
    m = input("Enter movie name: ")
    s = input("Enter seat number: ").upper()

    if m in bookings and s in bookings[m]:

        method, amt = bookings[m][s]

        if method == "Card":
            refund = calculate_total(200, 1, 30)
        else:
            refund = calculate_total(200, 1)

        del bookings[m][s]

        print("Booking cancelled")
        print("Refund amount:", refund)

    else:
        print("Booking not found")

def main():
    while True:
        print("\n1.List Shows")
        print("2.Book Tickets")
        print("3.View Bookings")
        print("4.Cancel Booking")
        print("5.Exit")

        n= int(input("Enter choice: "))

        if n == 1:
            list_shows()

        elif n == 2:
            list_shows()
            m = input("Enter movie name: ")
            k = int(input("Enter number of tickets: "))
            seats = []
            for i in range(k):
                s = input("Enter seat number: ").upper()
                seats.append(s)
            book_tickets(m, k, *seats)
        elif n== 3:
            view_bookings()
        elif n== 4:
            cancel_booking()
        else:
            print("Invalid choice")

main()
