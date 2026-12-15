import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from flights_pipe import get_flights_dataframe

load_dotenv()

# Load private key for key-pair authentication
with open("rsa_key.p8", "rb") as key_file:
    private_key = serialization.load_pem_private_key(
        key_file.read(),
        password=None,
        backend=default_backend()
    )

private_key_bytes = private_key.private_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)

# Create engine with key-pair auth (no password)
engine = create_engine(
    f"snowflake://{os.getenv('USER')}@{os.getenv('ACCOUNT')}/{os.getenv('DATABASE')}/{os.getenv('SCHEMA')}?warehouse={os.getenv('WAREHOUSE')}",
    connect_args={"private_key": private_key_bytes}
)

# Get flight data
df = get_flights_dataframe()
print(f"Loading {len(df)} rows into Snowflake...")

# Upload to Snowflake
df.to_sql(
    name="FLIGHT_PRICES",
    con=engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully")
engine.dispose()