# MCP Learning

A hands-on journey into the **Model Context Protocol (MCP)** using Python, FastMCP, and LangChain.

This repository contains beginner-friendly examples that explore how to build MCP servers, expose tools and resources, connect multiple servers to an MCP client, and integrate MCP with an LLM to execute tools based on natural-language instructions.

The goal is to understand MCP through practical implementation rather than just theory.

## What You'll Learn

- Understanding MCP architecture: Hosts, Clients, and Servers.
- Building MCP servers using FastMCP.
- Exposing Python functions as MCP tools.
- Exposing data through MCP resources.
- Working with STDIO and Streamable HTTP transports.
- Connecting multiple local and remote MCP servers.
- Integrating MCP with LangChain.
- Using LLM tool calling to execute MCP tools.
- Building an expense tracker backed by SQLite.
- Creating a proxy server for connecting to remote MCP servers.

## Tech Stack

- **Python 3.12+**
- **FastMCP** – Building MCP servers.
- **LangChain** – LLM and tool integration.
- **LangChain-Groq** – Connecting to Groq models.
- **SQLite** – Expense data storage.
- **aiosqlite** – Asynchronous SQLite operations.
- **uv** – Python project and dependency management.
- **python-dotenv** – Environment variable management.

## Repository Structure

```text
MCP-Learning/
│
├── src/
│   └── mcp_learning/
│       └── __init__.py
│
├── expense_tracker_server.py
├── remote_expense_server.py
├── sample_remote_server.py
├── proxy_server.py
├── mcp_client.py
│
├── categories.json
├── expenses.db
│
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

## Projects and Implementations

### 1. Basic MCP Server

**File:** `src/mcp_learning/__init__.py`

A simple MCP server built with FastMCP to understand the fundamentals of server creation and tool exposure.

**Tools:**

| Tool | Description |
|---|---|
| `roll_dice` | Rolls one or more six-sided dice. |
| `add_numbers` | Adds two numbers. |

Concepts covered:
- Creating a FastMCP instance.
- Using the `@mcp.tool` decorator.
- Defining tool arguments and return values.
- Starting the server using `mcp.run()`.

### 2. Expense Tracker MCP Server

**File:** `expense_tracker_server.py`

A practical MCP server that manages expense records using SQLite.

**Tools:**

| Tool | Description |
|---|---|
| `add_expenses` | Adds a new expense to the database. |
| `list_expenses` | Retrieves expenses within a date range. |
| `summarize` | Calculates expense totals grouped by category. |

**Resource:**

- `expense://categories` – Exposes expense category data in JSON format.

**Database structure:**

Each expense contains:
- ID
- Date
- Amount
- Category
- Subcategory
- Note

Concepts covered:
- SQLite database integration.
- CRUD-style operations through MCP tools.
- Parameterized SQL queries.
- Filtering records by date.
- Aggregations using `SUM()` and `GROUP BY`.
- Exposing JSON data through MCP resources.

The `categories.json` file contains the category and subcategory definitions.

### 3. Sample Remote MCP Server

**File:** `sample_remote_server.py`

A simple MCP server designed to demonstrate communication over Streamable HTTP.

**Tools:**

| Tool | Description |
|---|---|
| `add_numbers` | Adds two numbers. |
| `random_number` | Generates a random number within a specified range. |

**Resource:**

- `info://server` – Provides information about the server in JSON format.

Concepts covered:
- STDIO vs Streamable HTTP.
- Running an HTTP-based MCP server.
- Configuring host and port.
- Connecting to an MCP server through an HTTP endpoint.

### 4. Remote Expense Tracker

**File:** `remote_expense_server.py`

An HTTP-based version of the expense tracker.

It provides similar expense-management functionality while using asynchronous SQLite operations through `aiosqlite`.

**Tools:**

- `add_expense`
- `list_expenses`
- `summarize`

**Resource:**

- `expense:///categories`

Concepts covered:
- Deploying an MCP server for remote access.
- Asynchronous database operations.
- Connecting to a remote MCP endpoint.
- Working with Streamable HTTP.
- Understanding database storage in a deployed environment.

**Note:** This implementation uses a temporary directory for its SQLite database. Data stored there should not be treated as durable production storage.

### 5. MCP Proxy Server

**File:** `proxy_server.py`

Demonstrates how to create an MCP proxy using FastMCP.

The proxy connects to an existing remote MCP server and exposes it through another MCP server interface.

Concepts covered:
- MCP proxy architecture.
- Connecting local clients to remote MCP servers.
- Using `FastMCP.as_proxy()`.
- Exposing remote tools through a proxy.

Replace the placeholder server URL in the file with your deployed MCP endpoint before running it.

### 6. LangChain MCP Client

**File:** `mcp_client.py`

The main client implementation demonstrates how to connect multiple MCP servers and integrate their tools with an LLM.

It connects to:
- A local dice and addition server through STDIO.
- A local expense tracker through STDIO.
- A remote random-number server through Streamable HTTP.

**How it works:**

1. `MCPAdapter` establishes connections with the configured MCP servers.
2. `adapter.list_tools()` retrieves the available tools.
3. `ChatGroq` initializes the language model.
4. `bind_tools()` makes the MCP tools available to the LLM.
5. The LLM decides which tools are needed based on the user's prompt.
6. The client executes the requested tools.
7. Tool results are returned to the LLM.
8. The process continues until the LLM produces a final response.

This implementation uses a **manual tool-calling loop** to demonstrate how an LLM and external tools interact.

Concepts covered:
- Connecting multiple MCP servers.
- Using `MCPAdapter`.
- Integrating MCP tools with LangChain.
- LLM tool calling using `bind_tools()`.
- Executing tools using `ainvoke()`.
- Handling `ToolMessage`.
- Managing asynchronous operations using `async` and `await`.

## Getting Started

### Prerequisites

Make sure you have installed:

- Python 3.12 or later.
- [uv](https://docs.astral.sh/uv/).
- A Groq API key.

### 1. Clone the repository

```bash
git clone https://github.com/krisharora7/MCP-Learning.git

cd MCP-Learning
```

### 2. Install dependencies

This project uses `uv` for dependency management.

```bash
uv sync
```

This installs the dependencies specified in `pyproject.toml` and creates the project environment.

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API keys private. Do not commit your `.env` file.

### 4. Configure MCP server paths

Before running `mcp_client.py`, update the `SERVERS` configuration with paths appropriate for your machine.

The local STDIO server configurations should point to the correct Python/uv executable and server files.

The remote server configuration should contain your deployed MCP endpoint.

If your remote server requires authentication, configure the appropriate bearer token using the supported FastMCP client authentication mechanism. Never hardcode secrets in the repository.

### 5. Run the MCP client

After configuring the server paths and remote endpoint:

```bash
uv run python mcp_client.py
```

The client will connect to the configured MCP servers, retrieve their tools, and make them available to the Groq-powered LLM.

## Running the Sample HTTP Server Independently

You can also run the sample remote server separately:

```bash
uv run python sample_remote_server.py
```

By default, it starts an HTTP MCP server on:

```text
http://localhost:8000/mcp
```

You can connect an MCP-compatible client or Inspector to this endpoint using Streamable HTTP.

## Important Notes

- The local server configurations in `mcp_client.py` may need to be adjusted for your machine.
- Remote server URLs must point to active deployments.
- Some remote deployments may require authentication.
- The local expense tracker uses `expenses.db` in the project directory.
- The remote expense tracker currently uses a temporary database location.
- Never expose API keys, access tokens, or other secrets in source code.

## Learning Resources

- [Official MCP Documentation](https://modelcontextprotocol.io/)
- [FastMCP Documentation](https://gofastmcp.com/)
- [LangChain Documentation](https://docs.langchain.com/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Groq Documentation](https://console.groq.com/docs/overview)

## About This Repository

This repository is my hands-on learning journey with the Model Context Protocol.

I'm exploring how MCP makes it possible for AI applications to connect with external tools, data sources, and services through a standardized protocol.

The examples are intentionally kept simple so that beginners can understand the concepts and experiment with the implementations themselves.

If you're also learning MCP, feel free to explore the code, experiment with the examples, and build on top of them.

**If you find this repository helpful, consider giving it a ⭐!**
