class Movie:
    def __init__(self,movie_name : str, total_seats : int,ticket_price : int):
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.ticket_price = ticket_price
        self.booked_seats = 0 # start at  0
        
    def book_ticket(self,num_tickets):
        self.num_tickets = num_tickets
        
        if self.num_tickets > self.total_seats - self.booked_seats:
            print(f"Sorry! Only {self.total_seats} seats are available for {self.movie_name}.")
        else: 
            self.booked_seats += self.num_tickets
            self.total_seats -= self.num_tickets
            
            print("Your ticket has been booked.")
            print(f"Total Price = {self.ticket_price * num_tickets}")
            print()
            
            
    def show_status(self):
        print(f"Movie Name : {self.movie_name}")
        print(f"Booke tickets:{self.booked_seats}.")
        print(f"Available seats are: {self.total_seats}.")
        

m1 = Movie("Dhurandar",100,499)
m2 = Movie("KGF",100,500)

m1.book_ticket(50)
m1.show_status()
print("=======================")
m2.book_ticket(160)
m2.show_status()


