"""Stock portfolio tracker using manually defined example prices."""
import csv
from pathlib import Path

# Example prices only. These are not live market prices.
STOCK_PRICES: dict[str, float] = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "MSFT": 420.0,
    "GOOGL": 175.0,
    "AMZN": 190.0,
}


def calculate_portfolio(holdings: dict[str, int],
                        prices: dict[str, float] | None = None) -> tuple[dict[str, float], float]:
    """Calculate each holding's value and the total portfolio value."""
    price_table = prices if prices is not None else STOCK_PRICES
    values: dict[str, float] = {}
    for symbol, quantity in holdings.items():
        if symbol not in price_table:
            raise ValueError(f"Unknown stock symbol: {symbol}")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError(f"Quantity for {symbol} must be a positive whole number.")
        values[symbol] = price_table[symbol] * quantity
    return values, sum(values.values())


def save_portfolio_csv(holdings: dict[str, int], values: dict[str, float],
                       total: float, output_path: Path) -> None:
    """Save holdings and total value to a CSV file."""
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Stock", "Quantity", "Price per Share", "Investment Value"])
        for symbol, quantity in holdings.items():
            writer.writerow([symbol, quantity, STOCK_PRICES[symbol], f"{values[symbol]:.2f}"])
        writer.writerow([])
        writer.writerow(["TOTAL", "", "", f"{total:.2f}"])


def collect_holdings() -> dict[str, int]:
    """Collect valid stock symbols and quantities from the user."""
    holdings: dict[str, int] = {}
    allowed = ", ".join(STOCK_PRICES)
    print(f"Available stocks: {allowed}")
    print("Enter a blank stock symbol when you are finished.")

    while True:
        symbol = input("Stock symbol: ").strip().upper()
        if not symbol:
            if holdings:
                return holdings
            print("Enter at least one stock.")
            continue
        if symbol not in STOCK_PRICES:
            print("Unknown symbol. Choose one from the available list.")
            continue

        quantity_text = input(f"Quantity of {symbol}: ").strip()
        try:
            quantity = int(quantity_text)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Quantity must be a positive whole number.")
            continue
        holdings[symbol] = holdings.get(symbol, 0) + quantity


def main() -> None:
    """Run the interactive portfolio tracker."""
    print("Stock Portfolio Tracker")
    holdings = collect_holdings()
    values, total = calculate_portfolio(holdings)

    print("\nPortfolio summary")
    for symbol, quantity in holdings.items():
        print(f"{symbol}: {quantity} shares x ${STOCK_PRICES[symbol]:.2f} = ${values[symbol]:.2f}")
    print(f"Total investment: ${total:.2f}")

    save_choice = input("Save this result to portfolio.csv? (y/n): ").strip().lower()
    if save_choice == "y":
        output_path = Path.cwd() / "portfolio.csv"
        save_portfolio_csv(holdings, values, total, output_path)
        print(f"Portfolio saved to: {output_path}")
    else:
        print("CSV export skipped.")


if __name__ == "__main__":
    main()
