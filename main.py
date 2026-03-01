from hotelsystem import HotelSystem

def main():
    system = HotelSystem()
    system.load_reservations()
    system.load_guests()
    system.load_rooms()
    
    while True:
        print("HOTEL SYSTEM")
        print("1.Add Room")
        print("2.Add guest")
        print("3.Make reservation")
        print("4.Check In")
        print("5.Check Out")
        print("6.Exit")

        choice = int(input("Choose an action (1-6): "))

        if choice == 1:
            room_id = input("Room Id: ")
            room_type = input("Room Type: ")
            price_per_night = float(input("Price: "))
            system.add_room(room_id,room_type,price_per_night)

        if choice ==2:
            guest_id = int(input("Guest Id: "))
            name = input("Name: ")
            contact_number = int(input("Contact Number: "))
            system.add_guest(guest_id,name,contact_number)

        if choice ==3:
            room_number = int(input("Room Number: "))
            guest_id = int(input("Enter guest Id: "))
            check_in_date = input("Check in: ")
            check_out_date = input("Check out: ")
            system.make_reservation(guest_id,room_number,check_in_date,check_out_date)

        if choice ==4:
            reservation_id = int(input("Enter reservation Id: "))
            system.check_in(reservation_id)

        if choice ==5:
            reservation_id = int(input("Enter reservation Id: "))
            system.check_out(reservation_id)

        if choice  ==6:
            print("Exiting the program")
            break

if __name__ == "__main__":
    main()