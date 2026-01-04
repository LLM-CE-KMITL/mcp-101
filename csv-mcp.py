# python csv-mcp.py

from mcp.server.fastmcp import FastMCP
import pandas as pd
import os

# Initialize FastMCP server
mcp = FastMCP("CSV-Manager")

# Define the directory where CSVs will be stored
STORAGE_DIR = "/PATH/TO/csv_storage"

def get_path(filename: str) -> str:
    if not filename.endswith(".csv"):
        filename += ".csv"
    return os.path.join(STORAGE_DIR, filename)

@mcp.tool()
def create_csv(filename: str, data: list[dict]):
    """
    Creates a new CSV file with the provided data.
    - filename: Name of the file (e.g., 'users.csv')
    - data: A list of dictionaries representing rows (e.g., [{"name": "Alice", "age": 30}])
    """
    path = get_path(filename)
    if os.path.exists(path):
        return f"Error: File '{filename}' already exists."
    
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    return f"Success: File '{filename}' created with {len(data)} rows."

@mcp.tool()
def update_csv(filename: str, data: list[dict], mode: str = "append"):
    """
    Updates an existing CSV file.
    - mode: 'append' to add rows, or 'overwrite' to replace all content.
    """
    path = get_path(filename)
    if not os.path.exists(path):
        return f"Error: File '{filename}' does not exist."

    df_new = pd.DataFrame(data)
    
    if mode == "append":
        df_new.to_csv(path, mode='a', header=False, index=False)
        return f"Success: Appended {len(data)} rows to '{filename}'."
    else:
        df_new.to_csv(path, index=False)
        return f"Success: Overwrote '{filename}' with new data."

@mcp.tool()
def delete_csv(filename: str):
    """Deletes a CSV file from the storage."""
    path = get_path(filename)
    if os.path.exists(path):
        os.remove(path)
        return f"Success: File '{filename}' deleted."
    return f"Error: File '{filename}' not found."

if __name__ == "__main__":
    mcp.run()
