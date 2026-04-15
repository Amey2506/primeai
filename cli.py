import argparse
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Optional

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot import validators
from bot.logging_config import logger

console = Console()

def main():
    parser = argparse.ArgumentParser(
        description="Primetrade.ai Binance Futures Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    # Subcommands
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Place Order Command
    place_parser = subparsers.add_parser("place", help="Place a new MARKET or LIMIT order")
    place_parser.add_argument("--symbol", "-s", required=True, help="Trading symbol (e.g. BTCUSDT)")
    place_parser.add_argument("--side", "-d", required=True, choices=["BUY", "SELL"], help="Order side")
    place_parser.add_argument("--type", "-t", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    place_parser.add_argument("--qty", "-q", type=float, required=True, help="Quantity to trade")
    place_parser.add_argument("--price", "-p", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    if args.command == "place":
        try:
            # 1. Validation
            symbol = validators.validate_symbol(args.symbol)
            side = validators.validate_side(args.side)
            order_type = validators.validate_order_type(args.type)
            quantity = validators.validate_quantity(args.qty)
            price = validators.validate_price(args.price, order_type)

            # --- ENHANCED UI: Request Summary ---
            console.print(Panel(
                f"[bold cyan]Symbol:[/bold cyan] {symbol}\n"
                f"[bold cyan]Side:[/bold cyan] {side}\n"
                f"[bold cyan]Type:[/bold cyan] {order_type}\n"
                f"[bold cyan]Qty:[/bold cyan] {quantity}\n"
                f"[bold cyan]Price:[/bold cyan] {price if price else 'N/A'}",
                title="[bold yellow]Order Request Summary[/bold yellow]",
                expand=False
            ))

            # 2. Initialize Client
            with console.status("[bold green]Connecting to Binance Futures Testnet..."):
                client_wrapper = BinanceFuturesClient()
            
            # 3. Place Order
            with console.status("[bold green]Executing Order..."):
                result = place_order(client_wrapper, symbol, side, order_type, quantity, price)

            # --- ENHANCED UI: Success Response ---
            console.print("\n[bold green]✓ Order Executed Successfully![/bold green]")
            
            table = Table(title="Order Response Details", border_style="green")
            table.add_column("Property", style="bold white")
            table.add_column("Value", style="magenta")
            
            for key, value in result.items():
                table.add_row(key, str(value))
                
            console.print(table)

        except ValueError as ve:
            console.print(f"[bold red]Validation Error:[/bold red] {ve}")
            logger.error(f"CLI Validation Error: {ve}")
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")
            # Errors are logged inside the specific layers (client.py or orders.py)
            
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
