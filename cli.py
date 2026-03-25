import os
import typer
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from dotenv import load_dotenv

from bot.client import BinanceTestnetClient
from bot.validators import validate_all
from bot.orders import place_order_based_on_type
from bot.logging_config import logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

def load_client() -> BinanceTestnetClient:
    load_dotenv()
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_SECRET_KEY")
    
    if not api_key or not api_secret:
        console.print("[bold red]Error[/bold red]: API keys not found in environment or .env file.")
        console.print("Please set [bold yellow]BINANCE_TESTNET_API_KEY[/bold yellow] and [bold yellow]BINANCE_TESTNET_SECRET_KEY[/bold yellow].")
        raise typer.Exit(code=1)
        
    try:
        return BinanceTestnetClient(api_key, api_secret)
    except Exception as e:
        console.print(f"[bold red]Initialization Error[/bold red]: {str(e)}")
        raise typer.Exit(code=1)

@app.command("place-order")
def place_order(
    symbol: str = typer.Option(..., prompt="Enter symbol (e.g., BTCUSDT)", help="Trading pair symbol"),
    side: str = typer.Option(..., prompt="Enter side (BUY/SELL)", help="Order side"),
    order_type: str = typer.Option(..., "--type", "-t", prompt="Enter order type (MARKET/LIMIT)", help="Order type"),
    quantity: float = typer.Option(..., prompt="Enter quantity", help="Order quantity"),
    price: Optional[float] = typer.Option(None, help="Order price (required for LIMIT)")
):
    """Place a MARKET or LIMIT order on Binance Futures Testnet."""
    
    # Prompt for price if it's a limit order but price wasn't provided
    if order_type.upper() == 'LIMIT' and price is None:
        price_str = Prompt.ask("Enter price for LIMIT order")
        try:
            price = float(price_str)
        except ValueError:
            console.print("[bold red]Invalid price format.[/bold red]")
            raise typer.Exit(code=1)

    # Validate inputs
    is_valid, error_msg = validate_all(symbol, side, order_type, quantity, price)
    if not is_valid:
        console.print(f"[bold red]Validation Error[/bold red]: {error_msg}")
        raise typer.Exit(code=1)

    # Summary
    summary = f"""
[bold cyan]Order Summary[/bold cyan]
Symbol: [bold white]{symbol.upper()}[/bold white]
Side: [bold white]{side.upper()}[/bold white]
Type: [bold white]{order_type.upper()}[/bold white]
Quantity: [bold white]{quantity}[/bold white]
"""
    if order_type.upper() == 'LIMIT':
        summary += f"Price: [bold white]{price}[/bold white]\n"
        
    console.print(Panel(summary, title="Confirm Request", expand=False))
    
    if not Confirm.ask("Do you want to proceed with this order?"):
        console.print("[yellow]Order cancelled by user.[/yellow]")
        raise typer.Exit()

    # Place Order
    with console.status("[bold green]Placing order on Binance Testnet...[/bold green]"):
        client = load_client()
        try:
            response = place_order_based_on_type(client, symbol, side, order_type, quantity, price)
            
            # Extract details
            order_id = response.get('orderId', 'N/A')
            status = response.get('status', 'N/A')
            exec_qty = response.get('executedQty', 'N/A')
            avg_price = response.get('avgPrice', 'N/A')
            
            success_msg = f"""
[bold green]Order Placed Successfully![/bold green]
[bold white]Order ID:[/bold white] {order_id}
[bold white]Status:[/bold white] {status}
[bold white]Executed Qty:[/bold white] {exec_qty}
[bold white]Average Price:[/bold white] {avg_price}
"""
            console.print(Panel(success_msg, title="Success", border_style="green", expand=False))
            logger.info("Order placed successfully via CLI")
            
        except Exception as e:
            console.print(f"[bold red]Failed to place order[/bold red]: {str(e)}")
            raise typer.Exit(code=1)

@app.command("exchange-info")
def exchange_info():
    """Test API Keys by fetching exchange information."""
    with console.status("[bold green]Fetching exchange info...[/bold green]"):
        client = load_client()
        try:
            info = client.get_exchange_info()
            tz = info.get('timezone', 'N/A')
            server_time = info.get('serverTime', 'N/A')
            console.print(f"[bold green]Successfully connected![/bold green] Timezone: {tz}, Server Time: {server_time}")
        except Exception as e:
            console.print(f"[bold red]Failed to fetch info[/bold red]: {str(e)}")
            raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
