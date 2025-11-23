# toydbms.py
# Tiny file-based DBMS in Python

import os
import json

# --- Path where your database will be stored ---
DATA_DIR = "/mnt/c/Users/USER/Documents/db"  # Change this if needed

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

SCHEMA_FILE = os.path.join(DATA_DIR, "_schemas.json")

# --- Load or initialize schemas ---
if os.path.exists(SCHEMA_FILE):
    with open(SCHEMA_FILE, "r") as f:
        SCHEMAS = json.load(f)
else:
    SCHEMAS = {}

# --- ToyDB Class ---
class ToyDB:
    def __init__(self):
        self.data_dir = DATA_DIR
        self.schemas = SCHEMAS

    # --- Save schemas ---
    def _save_schemas(self):
        with open(SCHEMA_FILE, "w") as f:
            json.dump(self.schemas, f, indent=4)

    # --- Create Table ---
    def create_table(self, table_name, columns):
        if table_name in self.schemas:
            return f"Table '{table_name}' already exists."
        self.schemas[table_name] = columns
        self._save_schemas()
        table_file = os.path.join(self.data_dir, f"{table_name}.json")
        with open(table_file, "w") as f:
            json.dump([], f)
        return f"Table '{table_name}' created successfully."

    # --- Load Table ---
    def _load_table(self, table_name):
        if table_name not in self.schemas:
            raise Exception(f"Table '{table_name}' does not exist.")
        table_file = os.path.join(self.data_dir, f"{table_name}.json")
        if os.path.exists(table_file):
            with open(table_file, "r") as f:
                return json.load(f)
        return []

    # --- Save Table ---
    def _save_table(self, table_name, rows):
        table_file = os.path.join(self.data_dir, f"{table_name}.json")
        with open(table_file, "w") as f:
            json.dump(rows, f, indent=4)

    # --- Insert ---
    def insert(self, table_name, row):
        table = self._load_table(table_name)
        # Auto-increment ID
        if "id" in self.schemas[table_name] and "id" not in row:
            row["id"] = max([r.get("id", 0) for r in table] + [0]) + 1
        # Type check
        for col, typ in self.schemas[table_name].items():
            if col in row:
                if typ == "INT":
                    row[col] = int(row[col])
                elif typ == "FLOAT":
                    row[col] = float(row[col])
                elif typ == "TEXT":
                    row[col] = str(row[col])
                elif typ == "BOOL":
                    row[col] = bool(row[col])
        table.append(row)
        self._save_table(table_name, table)
        return f"Row inserted into '{table_name}'."

    # --- Select ---
    def select(self, table_name, columns=None, where=None):
        table = self._load_table(table_name)
        result = []
        for row in table:
            match = True
            if where:
                for k, v in where.items():
                    if row.get(k) != v:
                        match = False
                        break
            if match:
                if columns:
                    filtered = {col: row.get(col) for col in columns}
                    result.append(filtered)
                else:
                    result.append(row)
        return result

    # --- Update ---
    def update(self, table_name, new_values, where):
        table = self._load_table(table_name)
        count = 0
        for row in table:
            match = True
            for k, v in where.items():
                if row.get(k) != v:
                    match = False
                    break
            if match:
                for k, v in new_values.items():
                    row[k] = v
                count += 1
        self._save_table(table_name, table)
        return f"{count} row(s) updated in '{table_name}'."

    # --- Delete ---
    def delete(self, table_name, where):
        table = self._load_table(table_name)
        new_table = []
        count = 0
        for row in table:
            match = True
            for k, v in where.items():
                if row.get(k) != v:
                    match = False
                    break
            if match:
                count += 1
            else:
                new_table.append(row)
        self._save_table(table_name, new_table)
        return f"{count} row(s) deleted from '{table_name}'."
