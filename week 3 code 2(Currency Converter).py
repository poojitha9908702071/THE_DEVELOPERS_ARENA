def usd_to_inr(usd):
    return usd * 83   

def eur_to_inr(eur):
    return eur * 90

amount = float(input("Enter amount: "))
currency = input("USD or EUR? ").upper()

if currency == "USD":
    print("INR:", usd_to_inr(amount))
elif currency == "EUR":
    print("INR:", eur_to_inr(amount))
else:
    print("Invalid currency!")
