import streamlit as st 
from datetime import date

try:
    from user import UserManager
    from flight import Flight
    from Booking_manager import BookingManager
    from staff import Staff
except ImportError:
    st.error("Missing logic files (user.py, flight.py, etc.). Please ensure they are in the same folder.")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = None
if "current_user" not in st.session_state:
    st.session_state.current_user = None
if "flights" not in st.session_state:
    st.session_state.flights = []
if "user_manager" not in st.session_state:
    st.session_state.user_manager = UserManager()
if "booking_manager" not in st.session_state:
    st.session_state.booking_manager = BookingManager()
if "staff" not in st.session_state:
    st.session_state.staff=Staff("","","","")
if"Bookings"not in st.session_state:
    st.session_state.bookings=[]
st.session_state.staff.flights=st.session_state.flights
if "form_id" not in st.session_state:
    st.session_state.form_id = 0
if"signup_finished" not in st.session_state:
    st.session_state.signup_finished=False


def logout():
    for key in ["logged_in", "role", "current_user"]:
        st.session_state[key] = None
    st.session_state.logged_in = False
    st.rerun()

st.set_page_config(page_title="SkyRes Airline", page_icon="✈️", layout="wide")

if not st.session_state.logged_in:
    st.title("✈️ SkyRes Airline Reservation System")
    st.subheader("Explore the world with comfort and safety.")
    
    col_choice1, col_choice2 = st.columns(2)
    with col_choice1:
        if st.button("👤 Customer ", use_container_width=True):
            st.session_state.temp_role = "user"
    with col_choice2:
        if st.button("🛡️ Staff Administration", use_container_width=True):
            st.session_state.temp_role = "staff"

    if "temp_role" in st.session_state:
        if st.session_state.temp_role == "user":
            auth_tab1, auth_tab2 = st.tabs(["Login", "Sign Up"])
            with auth_tab1:
                email = st.text_input("Email")
                pwd = st.text_input("Password", type="password")
                if st.button("Enter Dashboard"):
                    if email.strip()!=""and pwd.strip()!="":
                      res = st.session_state.user_manager.login(email, pwd)
                      if res["success"]:
                        st.session_state.logged_in = True
                        st.session_state.role = "user"
                        st.session_state.current_user = st.session_state.user_manager.logged_user
                        st.rerun()
                      else: st.error(res["message"])
                    else:
                        st.warning("⚠️ Please enter both Email and Password.")
            
            with auth_tab2:
               if not st.session_state.signup_finished:
                 with st.form(key=f"signup_form_{st.session_state.form_id}", clear_on_submit=True):
                     st.subheader("Create New Account")
        
                     u_id = st.text_input("National ID / Passport", key=f"id_{st.session_state.form_id}")
                     u_name = st.text_input("Full Name", key=f"name_{st.session_state.form_id}")
                     u_email = st.text_input("Email Address", key=f"email_{st.session_state.form_id}")
                     u_pwd = st.text_input("Create Password", type="password", key=f"pwd_{st.session_state.form_id}")
        
                     submit = st.form_submit_button("Create My Account")
        
                 if submit:
                        if u_id.strip()!="" and u_name.strip()!="" and u_email.strip()!="" and u_pwd.strip()!="":
                          if not u_email.endswith("@gmail.com"):
                            st.error("Email must end with @gmail.com")
                          elif len(u_pwd) > 6:
                           st.error("Password must be at most 6 characters")
                          else:
                            res = st.session_state.user_manager.create_user(u_id, u_name, u_email, u_pwd, "", "")
                
                            if res["success"]:
                              st.session_state.signup_finished=True
                              st.success("Account Created Successfully ! ✅ ")
                              import time
                              time.sleep(1)
                              st.rerun()
                            else:
                             st.error(res["message"])
                        else:
                          st.warning("⚠️ Please fill in all fields (ID, Name, Email, and Password)!")
                          
                
                         
                       
                    
                
                        

            
        elif st.session_state.temp_role == "staff":
            staff_accounts = {
             "hanan@gmail.com": {"pwd": "1234", "name": "hanan"},
             "aya@gmail.com": {"pwd": "5566", "name": "aya"},
              "nour@gmail.com": {"pwd": "0000", "name": "nour"},
              "eman@gmail.com": {"pwd": "1111", "name": "eman"},
              "menna@gmail.com": {"pwd": "2222", "name": "menna"},
              "Basmala@gmail.com": {"pwd": "2620", "name": "Basmala"},
              "Demiana@gmail.com": {"pwd": "0202", "name": "Demiana"},
              "Randa@gmail.com": {"pwd": "0101", "name": "Randa"}
              

              }
            st.divider()
            s_email = st.text_input("Admin Email")
            s_pwd = st.text_input("Admin Password", type="password")

            if st.button("Staff Login"):
              if s_email.strip() != "" and s_pwd.strip() != "":
        
                if s_email in staff_accounts and s_pwd == staff_accounts[s_email]["pwd"]:
            
                  st.session_state.logged_in = True
                  st.session_state.role = "staff"
            
                  staff_info = staff_accounts[s_email] 
                  st.session_state.current_user = {
                 "name": staff_info["name"],
                 "id": f"STAFF-{s_email.split('@')[0].upper()}"
            }
            
                  st.success(f"Welcome back, {staff_info['name']}! ✅")
                  import time
                  time.sleep(1)
                  st.rerun()
                else:
                 st.error("❌ Invalid Admin Credentials or Unauthorized Access")
               
              else:
               st.warning("⚠️ Please enter both Admin Email and Password.")
              
              
            
             
                


elif st.session_state.role == "user":
    st.sidebar.title(f"Welcome, {st.session_state.current_user['name']}")
    u_menu = st.sidebar.radio("Home", ["My Profile", "Book a Flight", "My Bookings","available flights"])
    if st.sidebar.button("Logout"): logout()

    if u_menu == "My Profile":
        st.header("👤 Passenger Profile")
        with st.container(border=True):
            c1, c2 = st.columns(2)
            c1.write(f"Name: {st.session_state.current_user['name']}")
            c1.write(f"ID: {st.session_state.current_user['id']}")
            c2.write(f"Email: {st.session_state.current_user['email']}")
            res = st.session_state.booking_manager.get_user_bookings(st.session_state.current_user["id"])
            if res["success"]:
              active_bookings = [
               b for b in res["bookings"]
                if b.status != "canceled"
                             ]
              st.write(f"Total Bookings: {len(active_bookings)}")
            else:
             st.write("Total Bookings: 0")

    elif u_menu == "Book a Flight":
        st.header("🌍 Available Flights")
        if not st.session_state.flights:
            st.info("No flights available right now.")
        else:
            for i, f in enumerate(st.session_state.flights):
                with st.container(border=True):
                    col1, col2, col3 = st.columns([2, 2, 1])
                    with col1:
                        st.markdown(f"### {f.source} ➔ {f.destination}")
                        st.caption(f"Flight ID: {f.flight_id} | Gate: {f.gate}")
                    
                    with col2:
                        s_class = st.selectbox("Choose Class", ["Economy", "Business", "First Class"], key=f"cls_{i}")
                        current_price=f. price
                        if s_class=="Business":
                            current_price*=2.5
                        elif s_class=="First Class":
                            current_price*=4
                        st.markdown(f"**price:${current_price}**")
                    
                    
                    with col3:
                        pay_method = st.selectbox("Payment", ["Visa", "MasterCard", "PayPal"], key=f"pay_{i}")
                        if pay_method == "Visa":
                            v_id = st.text_input("Visa ID", placeholder="XXXX-XXXX-XXXX", key=f"v_id_{i}")
                            v_pwd = st.text_input("Visa Password", type="password", key=f"v_pwd_{i}")
    
                        elif pay_method == "MasterCard":
                            mc_id = st.text_input("MasterCard Account", key=f"mc_id_{i}")
                            mc_pwd = st.text_input("Account Password", type="password", key=f"mc_pwd_{i}")
    
                        elif pay_method == "PayPal":
                           pp_email = st.text_input("PayPal Email", placeholder="example@mail.com", key=f"pp_mail_{i}")
                           pp_pwd = st.text_input("PayPal Password", type="password", key=f"pp_pwd_{i}")
                           
                           
                        if st.button("Confirm & Pay", key=f"book_{i}", use_container_width=True):
                          is_valid = False
                          if pay_method == "Visa" and v_id and v_pwd: is_valid = True
                          elif pay_method == "MasterCard" and mc_id and mc_pwd: is_valid = True
                          elif pay_method == "PayPal" and pp_email and pp_pwd: is_valid = True
                          if is_valid: 
                            res = st.session_state.booking_manager.book_flight(st.session_state.current_user["id"], f, s_class.lower(), float(current_price),pay_method)
                          if res.get("success"):
                             st.success(f"Ticket booked via {pay_method} ✅")
                          else:
                             st.error(f"Error: {res.get('message', 'Unknown error')}")
                        else:
                               st.warning("⚠️ Please fill in all payment details before confirming.")
        
                        

    elif u_menu == "My Bookings":
        st.header("📄 My Tickets")
        res = st.session_state.booking_manager.get_user_bookings(st.session_state.current_user["id"])
        if res["success"]:
            for b in res["bookings"]:
                with st.expander(f"Ticket #{b.booking_id}"):
                    st.write(b.display_info_booking())
                    if st.button("Cancel Booking", key=f"cancel_{b.booking_id}"):
                        flight = next((f for f in st.session_state.flights if f.flight_id == b.flight_id), None)
                        cancel_res=st.session_state.booking_manager.cancel_booking(st.session_state.current_user["id"],b.booking_id, flight)
                        if cancel_res["success"]:
                          
                            if flight: flight.seats_economy += 1 
                      
                            st.success("flight canceled successfully")
                            import time
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error("faild to cancel flight")    
                        
    elif u_menu == "available flights":  
       st.header("🌍✈️ All Flights")
       
       if not st.session_state.flights:
            st.info("No flights are currently available. Please check again later.")
       else:
            for f in st.session_state.flights:
                with st.container(border=True):
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        st.markdown(f"### {f.source} ➔ {f.destination}")
                        
                        st.write(f"🆔 Flight ID: {f.flight_id}") 
                        st.write(f"📅 Date: {f.date} ")
                        st.write(f"🕒departure_time:{f.departure_time}")
                        st.write(f"🕒arrival_time:{f.arrival_time}")
                        st.write(f"🚪gate:{f.gate}")
     
                    with col2:
                        
                        st.metric(label="Available economy class Seats:", value=f.seats_economy)
                        st.metric(label="Available first class Seats:", value=f.seats_first)
                        st.metric(label="Available business class Seats:", value=f.seats_business)
                        
                        st.write("✈️ Ready for Takeoff")

            st.divider()
            st.caption("Contact support if you have questions about specific flight times.")
    
       
        

elif st.session_state.role == "staff":
    st.sidebar.title("🛠 Admin Portal")
    if st.sidebar.button("Logout"): logout()
    s_tab1, s_tab2 ,s_tab3= st.tabs(["Add New Flight", "Manage Flights & Gates","Set Flight Price"])

    with s_tab1:
        st.subheader("Add a New Flight")
        with st.form("flight_form",clear_on_submit=True):
            c1, c2 = st.columns(2)
            fid = c1.text_input("Flight id")
            gate = c2.text_input(" Gate")
            src = c1.text_input("Origin City")
            dst = c2.text_input("Destination City")
            f_date = st.date_input("Flight Date")
            price=st.text_input("price")
            seats_economy = st.number_input("Economy Seats Capacity", min_value=1, value=100)
            seats_first = st.number_input("first_ class Seats Capacity", min_value=1, value=100)
            seats_business = st.number_input("business Seats Capacity", min_value=1, value=100)
            if st.form_submit_button("Add Flight"):
                if fid.strip()!=" "and gate.strip()!=""and src.strip()!=""and dst.strip()!=""and price.strip()!="":
                  new_f = Flight(fid, src, dst, f_date,"12:00","15:00", gate,price,seats_economy ,seats_first, seats_business)
                  st.session_state.flights.append(new_f)
                  st.success(f"Flight {fid} is added")
                  import time
                  time.sleep(1)
                  st.rerun()
                else:
                    st.error(" ⚠️! All filds are required")

    with s_tab2:
        st.subheader("Flight Management")
        for i, f in enumerate(st.session_state.flights):
            with st.expander(f"Manage {f.flight_id}"):
                c1, c2, c3,c4,c5 = st.columns(5)
                f.gate = c1.text_input("Change Gate", value=f.gate, key=f"gate_edit_{i}")
                f.seats_economy = c2.number_input("Update Available economy_Seats", value=int(f.seats_economy), key=f"seat_eco_{i}")
                f.seats_business = c3.number_input("Update Available business_Seats", value=int(f.seats_business), key=f"seat_bis_{i}")
                f.seats_first = c4.number_input("Update Available first_Seats", value=int(f.seats_first), key=f"seat_edit_{i}")
                st.write("") # Spacer
                if c5.button("Remove Flight", key=f"del_{i}", use_container_width=True):
                    st.session_state.flights.remove(f)
                    st.rerun()
    with s_tab3:
        st.subheader("Set Flight Price")
        flight_id=st.text_input("Flight ID")
        price=st.number_input("price",min_value=0,key="price_val")
        if st.button("save price"):
          if"staff" in st.session_state:
              success=st.session_state.staff.set_flight_price(st.session_state.flights,flight_id,price)
              if success:
                  st.success("price updated successfully")
              else:
                   st.error("flight id not found")
          else:
            st.error("staff object not initialized.please login again.")