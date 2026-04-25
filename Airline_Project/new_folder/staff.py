class Staff:
    def __init__(self, name, staff_id, email, password):
        self.name = name
        self.staff_id = staff_id
        self.email = email
        self.password = password
        self.flights = []  
   
    def add_flight(self, flight):
        self.flights.append(flight)
        return {"success": True, "message": f"Flight {flight.flight_id} added successfully."}
 
  
    def edit_flight(self, flight_id, **kwargs):
        for flight in self.flights:
            if flight.flight_id == flight_id:
                for key, value in kwargs.items():
                    if hasattr(flight, key):  
                        setattr(flight, key , value)
                return {"success": True, "message": f"Flight {flight_id} updated successfully."}
        return {"success": False, "message": f"Flight {flight_id} not found."}

    def delete_flight(self, flight_id):
        for flight in self.flights:
            if flight.flight_id == flight_id:
                self.flights.remove(flight)
                return {"success": True, "message": f"Flight {flight_id} deleted successfully."}
        return {"success": False, "message": f"Flight {flight_id} not found."}

    def get_flight_by_id(self, flight_id):
        for flight in self.flights:
            if flight.flight_id == flight_id:
                return {"success": True, "flight": flight.flight_details()} 
        return {"success": False, "message": f"Flight {flight_id} not found."}

    def display_flights(self):
        if not self.flights:
            return {"success": False, "message": "No flights available."}
        flights_info = [flight.flight_details() for flight in self.flights]
        return {"success": True, "flights": flights_info}

    def assign_gate(self, flight, gate):
        if flight.gate is None or str(flight.gate).strip() == "":
            flight.gate = gate
            return {"success": True, "message": f"Gate {gate} assigned to flight {flight.flight_id}."}
        return {"success": False, "message": f"Flight already has gate {flight.gate}."}

    def change_gate(self, flight, new_gate):
        if flight.gate is not None and str(flight.gate).strip() != "":
            flight.gate = new_gate
            return {"success": True, "message": f"Gate changed to {new_gate}."}
        return {"success": False, "message": "No gate assigned yet."}

    def release_gate(self, flight):
        if flight.gate is not None and str(flight.gate).strip() != "":
            old_gate = flight.gate
            flight.gate = None
            return {"success": True, "message": f"Gate {old_gate} released."}
        return {"success": False, "message": "No gate to release."}
    def set_flight_price(self,flights, flight_id,price):
        for flight in flights:
            if flight.flight_id==flight_id:
                flight.price=price
                return True
        return False