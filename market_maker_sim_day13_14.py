import random

fair_price = 100.0
spread = 2.0
inventory = 0
cash = 0

skew_factor = 0.2

steps = 100

for t in range(steps):
    skew = inventory * skew_factor
    bid = fair_price - spread / 2 - skew
    ask = fair_price + spread / 2 - skew

    trade = random.choice(["buy", "sell"])

    if trade == "buy":
        inventory -= 1
        cash += ask
    else:
        inventory += 1
        cash -= bid
    print(f"Step {t}: Trade={trade}, Inventory={inventory}, Cash={cash:.2f}")

pnl = cash + inventory * fair_price
print("\nFinal inventory:", inventory)
print("Final P&L:", pnl)