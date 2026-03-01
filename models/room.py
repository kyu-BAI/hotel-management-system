class Room:
    def __init__(self,room_id,room_type,price_per_night,is_available = True):
        self.room_id = room_id
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_available = is_available
    
    def __str__(self):
        return F"Room id: {self.room_id}\nRoom Type: {self.room_type}\nPrice: {self.price_per_night}"
    
    def to_dict(self):
        return{
            "Room id":self.room_id,
            "Room type": self.room_type,
            "Price": self.price_per_night,
            "Is available": self.is_available
        }
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["Room id"],
            data["Room type"],
            data["Price"],
            data["Is available"]
        )