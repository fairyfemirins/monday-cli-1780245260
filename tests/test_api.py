"""Unit tests for Monday.com API client."""
import pytest
from unittest.mock import patch
from monday_cli.api import MondayAPI


@pytest.fixture
def api():
    """Fixture for MondayAPI with a mock token."""
    return MondayAPI(api_token="mock_token")


@patch("monday_cli.api.Client.execute")
def test_get_boards(mock_execute, api):
    """Test fetching boards."""
    mock_execute.return_value = {
        "boards": [
            {"id": "1", "name": "Test Board", "description": "Test Description"}
        ]
    }
    result = api.get_boards()
    assert len(result["boards"]) == 1
    assert result["boards"][0]["name"] == "Test Board"


@patch("monday_cli.api.Client.execute")
def test_get_board_items(mock_execute, api):
    """Test fetching items in a board."""
    mock_execute.return_value = {
        "boards": [
            {
                "items": [
                    {"id": "1", "name": "Test Item"}
                ]
            }
        ]
    }
    result = api.get_board_items("1")
    assert len(result["boards"][0]["items"]) == 1
    assert result["boards"][0]["items"][0]["name"] == "Test Item"


@patch("monday_cli.api.Client.execute")
def test_create_item(mock_execute, api):
    """Test creating an item."""
    mock_execute.return_value = {"create_item": {"id": "1"}}
    result = api.create_item("1", "Test Item")
    assert result["create_item"]["id"] == "1"


@patch("monday_cli.api.Client.execute")
def test_delete_item(mock_execute, api):
    """Test deleting an item."""
    mock_execute.return_value = {"delete_item": {"id": "1"}}
    result = api.delete_item("1")
    assert result["delete_item"]["id"] == "1"