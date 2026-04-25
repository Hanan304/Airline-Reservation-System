class Flight:
    def __init__( self,flight_id,source,destination, date, departure_time, arrival_time,gate,price,seats_economy=0,seats_business=0,seats_first=0
    ): 
        self.flight_id = flight_id
        self.source = source
        self.destination = destination
        self.date = date
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.gate = gate
        self.price=float(price)
        

        # current available seats
        self.seats_economy = int(seats_economy)
        self.seats_business = int(seats_business)
        self.seats_first = int(seats_first)

        # capacity (original seats) 
        self.capacity_economy = int(seats_economy)
        self.capacity_business = int(seats_business)
        self.capacity_first = int(seats_first)

    def flight_details(self):
        return {
            "Flight ID": self.flight_id,
            "From": self.source,
            "To": self.destination,
            "Date": self.date,
            "Departure": self.departure_time,
            "Arrival": self.arrival_time,
              "Gate": self.gate,
               "price":self.price,
            "Seats": {
                "Economy": self.seats_economy,
                "Business": self.seats_business,
                "First": self.seats_first
            }
        }

    def seat_availability(self, seat_class="economy", action="book"):
        """
        seat_class: "economy", "business", ."first"
        action: "book" or "cancel"
        """

        # -------- BOOK --------
        if action == "book":
            if seat_class == "economy":
                if self.seats_economy > 0:
                    self.seats_economy -= 1
                    return {"success": True, "message": "Seat booked successfully."}
                return {"success": False, "message": "No economy seats available."}

            elif seat_class == "business":
                if self.seats_business > 0:
                    self.seats_business -= 1
                    return {"success": True, "message": "Seat booked successfully."}
                return {"success": False, "message": "No business seats available."}

            elif seat_class == "first":
                if self.seats_first > 0:
                    self.seats_first -= 1
                    return {"success": True, "message": "Seat booked successfully."}
                return {"success": False, "message": "No first-class seats available."}

            return {"success": False, "message": "Invalid seat class."}

        # -------- CANCEL --------
        if action == "cancel":
            if seat_class == "economy":
                if self.seats_economy < self.capacity_economy:
                    self.seats_economy += 1
                    return {"success": True, "message": "Seat canceled successfully."}
                return {"success": False, "message": "No economy booking to cancel."}

            elif seat_class == "business":
                if self.seats_business < self.capacity_business:
                    self.seats_business += 1
                    return {"success": True, "message": "Seat canceled successfully."}
                return {"success": False, "message": "No business booking to cancel."}

            elif seat_class == "first":
                if self.seats_first < self.capacity_first:
                    self.seats_first += 1
                    return {"success": True, "message": "Seat canceled successfully."}
                return {"success": False, "message": "No first-class booking to cancel."}

            return {"success": False, "message": "Invalid seat class."}

        return {"success": False, "message": "Invalid action."}