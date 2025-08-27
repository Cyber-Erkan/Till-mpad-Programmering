from os import system
system('cls')
def calculate_monthly_payment(principal, annual_rate, years):
    procent = annual_rate / 100 /12
    months = years * 12
    return (principal * procent) / (1 - (1 + procent) ** -months)

principal = float(input("Lånebelopp: "))
annual_rate = float(input("Årsränta (%): "))
years = int(input("Löptid (år): "))


payment = calculate_monthly_payment(principal, annual_rate, years)
print(f"Din månatliga betalning är: {payment:.2f} kr")