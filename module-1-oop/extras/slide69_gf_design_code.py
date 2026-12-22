# Module 1, slide 69: The clearance request, written as a class
class ClearanceRequest:
    def __init__(self, resident, purpose):
        self.resident = resident
        self.purpose = purpose
        self.status = "Pending"

    def approve(self):
        self.status = "Approved"

    def __str__(self):
        return f"{self.resident}: {self.status}"


req = ClearanceRequest("Juan Dela Cruz", "Employment")
print(req)
req.approve()
print(req)
