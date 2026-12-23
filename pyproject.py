class Seller:
    def __init__(self,user_id,name,mobile):
        self.user_id=user_id
        self.name=name
        self.mobile=mobile
        self.item_id=input("Item id:")
        self.title=input("Item name:")
        self.starting_price=get_price("Starting price:")
        self.active=input("Auction active status:")=="1"

class Bidder:
    def __init__(self,user_id,name,mobile):
        self.user_id=user_id
        self.name=name
        self.mobile=mobile


def get_price(message):
    while True:
        try:
            price=float(input(message))
            if price<0:
                print("Enter price more than bidded.")
                continue
            return price
        except ValueError:
            print("enter a valid number.")


print("Seller registration")
seller=Seller(
    input("User id:"),
    input("Name:"),
    input("Mobile num:")
)
with open("seller_details.txt", "a") as f:
    f.write(f"User ID: {seller.user_id} |")
    f.write(f"Name: {seller.name} |")
    f.write(f"Mobile: {seller.mobile}|")
    f.write(f"Item ID: {seller.item_id} |")
    f.write(f"Item name: {seller.title} |")
    f.write(f"Starting price: {seller.starting_price} |")
    f.write(f"Auction active: {seller.active}\n")
if not seller.active:
    print("This auction is not active.")
else:
    bidders=[]

    for number in range(1, 3):
        print(f"\nBidder registration{number}")
        user_id=input("User id: ")

        while user_id==seller.user_id:
            print("The seller cant bid.")
            user_id=input("Enter different user id: ")

        bidders.append(Bidder(
            user_id,
            input("Name:"),
            input("Mobile num:")
        ))

        bidder = bidders[-1] 

        with open("bidder_details.txt", "a") as f:
            f.write(f"User ID: {bidder.user_id} |")
            f.write(f"Name: {bidder.name} |")
            f.write(f"Mobile: {bidder.mobile}")

    highest_bid = seller.starting_price
    winner=None
    turn=0

    while True:
        bidder=bidders[turn%2]
        print(f"\n{bidder.name}'s turn. Current highest bid: {highest_bid}")

        if input("would you like to bid (yes/no): ").lower()!="yes":
            if winner:
                print(f"{bidder.name}stopped.{winner.name} is the winner.")
            else:
                print("no one bidded.")
            break

        bid=get_price("Enter your bid: ")

        if bid<=highest_bid:
            print("bid must be higher than the current bid.")
            continue

        highest_bid=bid
        winner=bidder
        print(f"Bid accepted.Current highest bid:{highest_bid}")
        turn+=1

    with open("auction_result.txt", "w") as f:
        f.write(f"Item: {seller.title}|")
        f.write(f"Final bid: {highest_bid}|")
        f.write(f"Winner: {winner.name if winner else 'No bids'}")
    print("Auction result saved in auction_result.txt")