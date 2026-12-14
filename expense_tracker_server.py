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
def list_expenses(start_date, end_date):
    '''List all expense entries from the database.'''

    with sqlite3.connect(DB_PATH) as c:
        # Fetch all expenses in insertion order
        cur = c.execute("SELECT * FROM expenses WHERE date BETWEEN ? AND ? ORDER BY id ASC", (start_date, end_date))

        # Get column names
        cols = [d[0] for d in cur.description]

        # Convert rows into dictionaries
        return [dict(zip(cols, r)) for r in cur.fetchall()]

@mcp.tool
def summarize(start_date, end_date, category=None):
    '''Summarize expenses by categpry within an inclusive date range'''
    with sqlite3.connect(DB_PATH) as c:
        query = (
            '''
            SELECT category, SUM(amount) AS total_amount
            FROM expenses 
            WHERE date BETWEEN ? AND ?
            '''
        )
        params = [start_date, end_date]
        if category:
            query += 'AND category = ?'
            params.append(category)

        query += ' GROUP BY category ORDER BY category ASC'
        curr = c.execute(query, params)
        cols = [d[0] for d in curr.description]
        return [dict(zip(cols,r)) for r in curr.fetchall()]

# Start the MCP server when this file runs directly
if __name__ == '__main__':
    mcp.run()