import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

def get_client() -> Client:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY") or os.getenv("SUPABASE_ANON_KEY")
    return create_client(url, key)

def get_ko_time(iso_str: str) -> str:
    dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
    kst = timezone(timedelta(hours=9))
    return dt.astimezone(kst).strftime("%Y-%m-%d %H:%M:%S")

def list_items():
    supabase = get_client()
    return supabase.table("item").select("*").order("created_at", desc=True).execute().data

def get_item(item_id: str):
    supabase = get_client()
    return supabase.table("item").select("*").eq("id", item_id).single().execute().data

def create_item(name: str, price: int, rate: float):
    supabase = get_client()
    return supabase.table("item").insert({
        "name": name,
        "price": price,
        "rate": rate
    }).execute().data[0]

def update_item(item_id: str, name: str, price: int, rate: float):
    supabase = get_client()
    return supabase.table("item").update({
        "name": name,
        "price": price,
        "rate": rate
    }).eq("id", item_id).execute().data[0]

def delete_item(item_id: str):
    supabase = get_client()
    return supabase.table("item").delete().eq("id", item_id).execute().data