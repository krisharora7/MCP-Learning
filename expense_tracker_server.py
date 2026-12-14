from fastmcp import FastMCP
import os
import sqlite3

# Set database path in the same folder as this file
DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

# Create MCP server
mcp = FastMCP(name='ExpenseTracker')


def init_db():
    # Create database table if it doesn't exist
    with sqlite3.connect(DB_PATH) as c:
        c.execute('''
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            subcategory TEXT DEFAULT '',
            note TEXT DEFAULT ''
        )
        ''')


# Initialize database when the module loads
init_db()


@mcp.tool
def add_expenses(date, amount, category, subcategory="", note=""):
    '''Add a new expense entry to the database.'''

    with sqlite3.connect(DB_PATH) as c:
        # Insert expense details using parameterized query
        cur = c.execute(
            "INSERT INTO expenses(date, amount, category, subcategory, note) VALUES (?,?,?,?,?)",
            (date, amount, category, subcategory, note)
        )

        # Return ID of the newly added expense
        return {'status': 'ok', 'id': cur.lastrowid}


@mcp.tool
def list_expenses():
    '''List all expense entries from the database.'''

    with sqlite3.connect(DB_PATH) as c:
        # Fetch all expenses in insertion order
        cur = c.execute("SELECT * FROM expenses ORDER BY id ASC")

        # Get column names
        cols = [d[0] for d in cur.description]

        # Convert rows into dictionaries
        return [dict(zip(cols, r)) for r in cur.fetchall()]


# Start the MCP server when this file runs directly
if __name__ == '__main__':
    mcp.run()