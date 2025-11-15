from supabase import create_client
from storage3 import StorageClient
from dotenv import load_dotenv()
import requests
import os 

load_dotenv()
url = os.getenv(SUPABASE_URL)
key = os.getenv(SUPABASE_KEY)

supabase = create_client(url, key)

# direct storage client using service JWT
storage = StorageClient(f"{url}/storage/v1", headers={
    "Authorization": f"Bearer {key}",
    "apikey": key
})

buckets = storage.list_buckets()
print("Buckets:", [b.name for b in buckets])

files = storage.from_("radio_snippets").list()
print("Files:", files)
