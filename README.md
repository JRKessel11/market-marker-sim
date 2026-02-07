# Market Maker Simulator
This project simulates a simple market making strategy to illustrate how inventoyr risk affects P&L and how inventory-based skew can reduce risk

# Simulator Models
- A fixed fair price
- Bid and ask quotes around fair value
- random order flow hitting the bids and asks
- Inventory accumulation and depreciation over time
- Cash P&L and mark to market P&L

# Idea
- Without managing your inventory, a market maker can accumulate large positions and experience volatility related to their P&L
- When introducing skew, it adjusts quotes accordingly which reduces exposure and stabilizes risk

# Inventory Skew
- When inventory becomes to heavy long, quotes are skewed to encourage selling (and vice versa)

# Limitations
- Order flow is random
- No transaction costs