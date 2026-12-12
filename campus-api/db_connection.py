import psycopg
from dotenv import load_dotenv
import os

# Load variables from .env
load_dotenv()

# Read database URL
DATABASE_URL = os.getenv("DATABASE_URL")

# Connect Python to PostgreSQL
def get_conn():
    conn = psycopg.connect(DATABASE_URL)
    return conn
