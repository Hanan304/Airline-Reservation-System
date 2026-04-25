class Booking:
    def __init__(
        self,
        booking_id,
        user_id,
        flight_id,
        Seat_number,
        price,
        
        booking_date,
        class_type,
        payment_method="Visa",
        status="confirmed",
        payment_status="paid"
    ):
        self.booking_id = booking_id
        self.user_id = user_id
        self.flight_id = flight_id
        self.Seat_number = Seat_number
        self.booking_date = booking_date
        self.class_type = str(class_type)
        self.payment_method = payment_method
        
  
        if float( price )> 0:
           self.price =float(price)
        else:
            self.price = 0.00
            
        self.status = status
        self.payment_status = payment_status

    def display_info_booking(self):
 
        return {
            "Booking ID": self.booking_id,
            "User ID": self.user_id,
            "Flight": self.flight_id,
            "price":self.price,
            "Seat Number": self.Seat_number,
            "Class": self.class_type,
         
            "Method": self.payment_method, 
            "Date": self.booking_date,
            "Status": self.status,
            "Payment": self.payment_status
        }
    def cancel_booking(self):
        self.status="canceled"
        self.payment_status="refunded"
        return True