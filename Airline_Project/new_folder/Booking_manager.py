from Booking import Booking
from datetime import date

class BookingManager:
    def __init__(self):
         self.bookings = [] 

    def book_flight(self, user_id, flight, seat_class, current_price,payment_method):
       
        for b in self.bookings:
            if b.user_id == user_id and b.flight_id == flight.flight_id and b.status != "canceled":
                return {"success": False, "message": "You already booked this flight."}

       
        seat_result = flight.seat_availability(seat_class, action="book")
        if not seat_result["success"]: 
            return seat_result
        booking_id = f"B{len(self.bookings)+1:04d}"
        final_seat=f"s{len(self.bookings)+1:04d}"
        new_booking = Booking(
            booking_id=booking_id,
            user_id=user_id,
            flight_id=flight.flight_id,
            Seat_number=final_seat,
            price=float( current_price),
            booking_date=str(date.today()),
            class_type=seat_class  ,
            payment_method=payment_method
                             
        )

        self.bookings.append(new_booking)
        return {"success": True, "message": "Flight booked successfully.", "booking": new_booking}

    def cancel_booking(self, user_id, booking_id, flight):
        for b in self.bookings:
            if b.booking_id == booking_id and b.user_id == user_id:
                if b.status == "canceled":
                    return {"success": False, "message": "Booking already canceled."}

                flight.seat_availability(b.class_type, action="cancel")
                b.cancel_booking()
                return {"success": True, "message": "Booking canceled successfully."}

        return {"success": False, "message": "Booking not found."}

    def get_user_bookings(self, user_id):
        user_bookings = [b for b in self.bookings if b.user_id == user_id]

        if not user_bookings:
            return {"success": False, "message": "No bookings found.", "bookings": []}

        return {"success": True, "bookings": user_bookings}