import json
import os
import requests
from datetime import datetime, timezone

# ඔයාට data/thumbnails ගන්න ඕන API හෝ URL එක මෙතනට දාන්න
SOURCE_URL = os.environ.get("SOURCE_URL", "https://example.com/api/willow-matches")
OUTPUT_FILE = "matches.json"

def fetch_and_update():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    try:
        # API/Page එකෙන් data ගැනීම (අවශ්‍ය නම් cookies/headers මෙතනට add කරන්න)
        response = requests.get(SOURCE_URL, headers=headers, timeout=15)
        response.raise_for_status()
        raw_data = response.json()  # HTML page එකක් නම් BeautifulSoup (bs4) පාවිච්චි කරන්න

        updated_matches = []
        
        # ඔයාගේ data structure එකට අනුව loop එක වෙනස් කරගන්න
        for item in raw_data.get("matches", []):
            updated_matches.append({
                "id": item.get("id"),
                "title": item.get("title"),
                "series": item.get("series"),
                "status": item.get("status"),
                "thumbnail": item.get("thumbnail_url"),  # Auto-update වෙන thumbnail link එක
                "stream_url": item.get("watch_url")
            })

        output_data = {
            "last_updated": datetime.now(timezone.utc).isoformat(),
            "total": len(updated_matches),
            "matches": updated_matches
        }

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
            
        print(f"Successfully updated {OUTPUT_FILE}")

    except Exception as e:
        print(f"Error updating thumbnails: {e}")
        exit(1)

if __name__ == "__main__":
    fetch_and_update()
