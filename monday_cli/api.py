"""Monday.com API client using GraphQL."""
import os
import requests
from gql import gql, Client
from gql.transport.requests import RequestsHTTPTransport
from typing import Optional, Dict, Any


class MondayAPI:
    """Client for interacting with Monday.com's GraphQL API."""

    def __init__(self, api_token: Optional[str] = None):
        """Initialize the API client with an optional API token."""
        self.api_token = api_token or os.getenv("MONDAY_API_TOKEN")
        if not self.api_token:
            raise ValueError("Monday.com API token not provided.")
        
        self.headers = {
            "Authorization": self.api_token,
            "Content-Type": "application/json",
        }
        
        self.transport = RequestsHTTPTransport(
            url="https://api.monday.com/v2",
            headers=self.headers,
            verify=True,
            retries=3,
        )
        self.client = Client(transport=self.transport, fetch_schema_from_transport=True)

    def execute_query(self, query: str, variables: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Execute a GraphQL query and return the response."""
        try:
            gql_query = gql(query)
            result = self.client.execute(gql_query, variable_values=variables)
            return result
        except Exception as e:
            raise Exception(f"Failed to execute query: {e}")

    def get_boards(self) -> Dict[str, Any]:
        """Fetch all boards accessible with the API token."""
        query = """
        query {
            boards {
                id
                name
                description
            }
        }
        """
        return self.execute_query(query)

    def get_board_items(self, board_id: str) -> Dict[str, Any]:
        """Fetch all items in a specific board."""
        query = """
        query($boardId: ID!) {
            boards(ids: [$boardId]) {
                items {
                    id
                    name
                }
            }
        }
        """
        variables = {"boardId": board_id}
        return self.execute_query(query, variables)

    def create_item(self, board_id: str, item_name: str, column_values: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Create a new item in a board."""
        query = """
        mutation($boardId: ID!, $itemName: String!, $columnValues: JSON) {
            create_item(board_id: $boardId, item_name: $itemName, column_values: $columnValues) {
                id
            }
        }
        """
        variables = {
            "boardId": board_id,
            "itemName": item_name,
            "columnValues": column_values or {},
        }
        return self.execute_query(query, variables)

    def delete_item(self, item_id: str) -> Dict[str, Any]:
        """Delete an item by ID."""
        query = """
        mutation($itemId: ID!) {
            delete_item(item_id: $itemId) {
                id
            }
        }
        """
        variables = {"itemId": item_id}
        return self.execute_query(query, variables)