
import os
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv(override=True)

required = [
    "LANGFUSE_PUBLIC_KEY",
    "LANGFUSE_SECRET_KEY",
    "LANGFUSE_BASE_URL",
]

missing = [key for key in required if not os.getenv(key)]

if missing:
    raise RuntimeError(f"Missing variables: {missing}")

print("Environment variables loaded successfully.")

client = get_client()

if not client.auth_check():
    raise RuntimeError("Authentication failed.")

print("Langfuse authentication successful!")

with client.start_as_current_observation(
    as_type="span",
    name="wonderbuddy-connection-test",
) as span:
    span.update(output={"status": "success"})

client.flush()

print("Test trace submitted successfully.")
