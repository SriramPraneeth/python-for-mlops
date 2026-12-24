import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.environ.get("APP_NAME", "ML Service")
environment = os.environ.get("ENVIRONMENT", "development")
port = int(os.environ.get("PORT", "5000"))
batch_size = int(os.environ.get("BATCH_SIZE", "16"))
debug = os.environ.get("DEBUG", "false").lower()

if not app_name.strip():
    raise ValueError("Application name cannot be empty")
if environment not in ["development", "testing", "production"]:
    raise ValueError("Invalid environment")
if not 1 <= port <= 65535:
    raise ValueError("Port must be between 1 and 65535")
if debug not in ["true", "false"]:
    raise ValueError("Debug must be true or false")
if batch_size <= 0:
    raise ValueError("Batch size must be a positive integer")


print(f"Application Name: {app_name}")
print(f"Environment: {environment}")
print(f"Port: {port}")
print(f"Debug: {debug}")
print(f"Batch Size: {batch_size}")