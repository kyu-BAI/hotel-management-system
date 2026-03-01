import json
import os
from models.room import Room
from models.guest import Guest
from models.reservation import Reservation


class HotelSytem:
    def __init__(self):
        self.rooms = {}
        self.guests = {}
        self.reservations = {}
        self.next_reservation_id = 1
        self.next_room_id = 1
        self.next_guest_id = 1
        self.load_reservations()
        self.load_rooms()
        self.load_guests()

    def save_room(self):
        with open("data/rooms.json", "w")as file:
            json.dump([room.to_dict()
                      for room in self.rooms.values()], file, indent=4)

    def save_reservation(self):
        with open("data/reservations.json", "w")as file:
            json.dump([reservation.to_dict()
                      for reservation in self.reservations.values()], file, indent=4)

    def save_guest(self):
        with open("data/guests.json", "w")as file:
            json.dump([guest.to_dict()
                      for guest in self.guests.values()], file, indent=4)

    def add_room(self, room_id, room_type, price_per_night):
        room = Room(room_id, room_type, price_per_night)

        self.rooms[room_id] = room
        self.save_room()

    def add_guest(self, guest_id, name, contact_number):
        guest = Guest(guest_id, name, contact_number)
        self.guests[guest_id] = guest
        self.save_guest()

    def make_reservation(self,guest_id, room_id, check_in, check_out):

        if room_id not in self.rooms:
            print("Room not found")
            return
        if guest_id not in self.guests:
            print("Guest not Found")
            return

        reservation = Reservation(
            self.next_reservation_id,
            guest_id,
            room_id,
            check_in,
            check_out
        )

        self.reservations[self.next_reservation_id] = reservation
        self.next_reservation_id += 1

        self.save_reservation()
        print("Reservation Saved")

    def check_in(self, reservation_id):
        reservation = self.reservations(reservation_id)
        if not reservation:
            print("Reservation not Found")
            return

        if reservation.is_checked_in:
            print("Guest already checked in")
            return

        for room in self.rooms.values():
            if room.room_id == reservation.room_id:
                if not room.is_available:
                    print("Room currently booked")
                    return

                room.is_available = False
                reservation.is_checked_in = True
                print("Checked In!")
                self.save_reservation()
                self.save_room()
                return

    def check_out(self, reservation_id):
        reservation = self.reservations(reservation_id)

        if reservation:
            print("Reservation Found")
            return
        
        if not reservation.is_checked_in:
            print("Guest already checked out")
            return

        for room in self.rooms.values():
            if room.room_id == reservation.room_id:
                if room.is_available:
                    print("Room currently not booked")
                    return

                room.is_available = True
                reservation.is_checked_in = False
                print("Checked out!")
                self.save_reservation()
                self.save_room()
                return

    def load_rooms(self):

        try:
            with open("data/rooms.json", "r")as file:
                data = json.load(file)

            for room_data in data:
                new_room = Room.from_dict(room_data)
                self.rooms [new_room.room_id] = new_room
        except FileNotFoundError:
            pass

    def load_guests(self):

        try:
            with open("data/guests.json", "r")as file:
                data = json.load(file)

            for guest_data in data:
                new_guest = Guest.from_dict(guest_data)
                self.guests  [new_guest.guest_id] = new_guest
        except FileNotFoundError:
            pass

    def load_reservations(self):

        try:
            with open("data/reservations.json", "r")as file:
                data = json.load(file)

            for reservation_data in data:
                new_reservation = Reservation.from_dict(reservation_data)
                self.reservations  [
                    new_reservation.reservation_id] = new_reservation
        except FileNotFoundError:
            if self.reservations:
                self.next_reservation_id = max(self.next_reservation_id.keys()) +1
            pass
