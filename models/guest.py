class Guest:
    def __init__(self,guest_id,name,contact_number):
        self.guest_id = guest_id
        self.name = name
        self.contact_number = contact_number
    
    def __str__(self):
        return f"Guest ID: {self.guest_id}\nName: {self.name}\nContact Number: {self.contact_number}"
    
    def to_dict(self):
        return{
            "Guest Id": self.guest_id,
            "Name": self.name,
            "Contact Number": self.contact_number
        }
    
    @classmethod
    def from_dict(cls,data):
        return cls (
            data["Guest Id"],
            data["Name"],
            data["Contact Number"]
        )