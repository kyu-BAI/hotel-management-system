
class Reservation:
    def __init__(self,reservation_id,guest_id,room_id,check_in_date,check_out_date,is_checked_in = True):
        self.reservation_id = reservation_id
        self.guest_id = guest_id
        self.room_id = room_id
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.is_checked_in = is_checked_in
    
    def calculate_total(self,room_price):
        days = self.check_in_date - self.check_out_out

        total = days * room_price
        return total
    def __str__(self):
        return F"Reservation Id: {self.reservation_id}\nGuest Id: {self.guest_id}\nRoom Number: {self.room_id}\nCheck in: {self.check_in_date}\nCheck out: {self.check_out_date}Due: {self.calculate_total}"
    
    def to_dict(self):
        return{
            "Reservation Id":self.reservation_id,
            "Guest Id": self.guest_id,
            "Room number": self.room_id,
            "Check In": self.check_in_date,
            "Check Out": self.check_out_date,
            "Is checked in": self.is_checked_in
        }
    @classmethod
    def from_dict(cls,data):
        return cls (
            data["Reservation Id"],
            data["Guest Id"],
            data["Room Number"],
            data["Check In"],
            data["Check Out"],
            data["Is checked in"]
        )