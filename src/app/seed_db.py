"""
Legacy bulk seed using PostgreSQL-specific features (`COPY`, savepoints).

This project defaults to **Microsoft SQL Server**. For SQL Server, load reference data with
SSMS, `bcp`, or an ETL tool instead of this script.

To use this script you need `DATABASE_BACKEND=postgresql` and `pip install psycopg2-binary`
(see `requirements-dev.txt`).
"""

import os
from io import StringIO

import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.environ.get("POSTGRES_SERVER", "localhost")
DB_PORT = os.environ.get("POSTGRES_PORT", "5432")
DB_NAME = os.environ.get("POSTGRES_DB", "dev-db")
DB_USER = os.environ.get("POSTGRES_USER", "user")
DB_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "password")
SEED_FILE = os.environ.get("SEED_FILE", "dump.sql")


def seed_database():
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
    )
    cursor = conn.cursor()
    with open(f"./app/data/{SEED_FILE}", "r") as sql_file:
        command = ""
        inside_copy = False
        data_lines = []
        constraints = []

        for line in sql_file:
            # Skip comments and empty lines
            if line.startswith("--") or line.strip() == "":
                continue

            # Handle COPY command
            if line.strip().startswith("COPY") and not inside_copy:
                inside_copy = True
                command = line.strip()
                continue

            # End of COPY data section
            if inside_copy and line.strip() == "\\.":
                try:
                    cursor.copy_expert(command, data_lines_to_file(data_lines))
                except Exception as e:
                    print(f"Error executing COPY command: {command}\n{e}")
                inside_copy = False
                data_lines = []
                command = ""
                continue

            # for COPY
            if inside_copy:
                data_lines.append(line)
                continue

            # Collect ALTER TABLE ADD CONSTRAINT commands separately
            if "ALTER TABLE" in line and "ADD CONSTRAINT" in line:
                constraints.append(line)
                continue

            # Handle regular SQL commands
            command += line
            if line.strip().endswith(";"):
                try:
                    cursor.execute(command)
                except Exception as e:
                    print(f"Error executing command: {command}\n{e}")
                command = ""

        # Execute collected constraints individually
        for constraint in constraints:
            try:
                cursor.execute("SAVEPOINT before_constraint;")
                cursor.execute(constraint)
                conn.commit()  # Commit if successful
            except Exception as e:
                print(f"Error executing constraint: {constraint}\n{e}")
                cursor.execute("ROLLBACK TO SAVEPOINT before_constraint;")
            finally:
                cursor.execute("RELEASE SAVEPOINT before_constraint;")

    conn.commit()
    cursor.close()
    conn.close()
    print("Successfully seeded data into db")


def data_lines_to_file(data_lines):
    """
    Converts a list of COPY data lines into a readable file-like object.
    """
    return StringIO("".join(data_lines))


if __name__ == "__main__":
    seed_database()
