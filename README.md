# Monday.com CLI

A command-line interface (CLI) for interacting with Monday.com, enabling automation, scripting, and integration into developer workflows.

## Features
- **Authentication:** API token management via environment variables or config file.
- **Boards:** List, create, or delete boards.
- **Items:** List, create, update, or delete items.
- **Columns:** List or update columns.
- **Updates:** Add or read updates on items.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/femirins/monday-cli.git
   cd monday-cli
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -e .
   ```

## Configuration
1. Configure your Monday.com API token:
   ```bash
   monday-cli configure
   ```
   - Enter your API token when prompted.
   - The token is saved to `~/.monday-cli/config.env`.

## Usage
### List Boards
```bash
monday-cli boards
```

### List Items in a Board
```bash
monday-cli items --board-id <BOARD_ID>
```

### Create an Item
```bash
monday-cli create-item --board-id <BOARD_ID> --name "New Item" --column-values '{"status": "Working on it"}'
```

## License
This project is licensed under the **MIT License**.