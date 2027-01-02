## DB connection Test

import os
from dotenv import load_dotenv
import psycopg

load_dotenv()

conn = psycopg.connect(os.getenv("DATABASE_URL"))

print("PostgreSQL connected successfully!")

conn.close()


