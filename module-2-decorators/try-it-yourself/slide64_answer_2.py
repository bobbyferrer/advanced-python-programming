# Module 2, slide 64: A barangay clearance request from one line of text
class ClearanceRequest:
    FEE = 50.00          # same fee for everyone
    count = 0

    def __init__(self, name, purpose):
        self.name = name
        self.purpose = purpose
        ClearanceRequest.count = ClearanceRequest.count + 1

    @classmethod
    def from_text(cls, text):
        name, purpose = text.split(",")
        return cls(name.strip(), purpose.strip())


req = ClearanceRequest.from_text("Juan Dela Cruz, Employment")
print(req.name, "|", req.purpose, "|", req.FEE)
print(ClearanceRequest.count, "request(s)")
