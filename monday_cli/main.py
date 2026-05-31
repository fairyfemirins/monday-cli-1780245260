"""Monday.com CLI using Click."""
import os
import click
from dotenv import load_dotenv
from monday_cli.api import MondayAPI
from monday_cli.config import save_api_token, load_api_token

# Load environment variables
load_dotenv()


@click.group()
def cli():
    """Monday.com CLI tool for interacting with boards, items, and updates."""
    pass


@cli.command()
@click.option("--token", prompt="Enter your Monday.com API token", help="Monday.com API token")
def configure(token: str):
    """Configure the Monday.com API token."""
    save_api_token(token)
    click.echo("API token saved successfully.")


@cli.command()
def boards():
    """List all boards."""
    api = MondayAPI()
    result = api.get_boards()
    for board in result.get("boards", []):
        click.echo(f"ID: {board['id']}, Name: {board['name']}")


@cli.command()
@click.option("--board-id", prompt="Enter board ID", help="Board ID")
@click.option("--name", prompt="Enter item name", help="Item name")
@click.option("--column-values", default="{}", help="Column values as JSON")
def create_item(board_id: str, name: str, column_values: str):
    """Create a new item in a board."""
    import json
    api = MondayAPI()
    try:
        column_values_dict = json.loads(column_values)
    except json.JSONDecodeError:
        click.echo("Invalid JSON for column values.")
        return
    
    result = api.create_item(board_id, name, column_values_dict)
    click.echo(f"Item created with ID: {result['create_item']['id']}")


@cli.command()
@click.option("--board-id", prompt="Enter board ID", help="Board ID")
def items(board_id: str):
    """List all items in a board."""
    api = MondayAPI()
    result = api.get_board_items(board_id)
    for board in result.get("boards", []):
        for item in board.get("items", []):
            click.echo(f"ID: {item['id']}, Name: {item['name']}")


if __name__ == "__main__":
    cli()