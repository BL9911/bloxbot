import re
import requests

#since Roblox's API uses universe IDs for game info, we need to convert place IDs to universe IDs first
def place_id_to_universe_id(place_id):
    url = f"https://apis.roblox.com/universes/v1/places/{place_id}/universe"
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
        return data.get("universeId")
    print(f"Place lookup failed ({response.status_code}): {response.text}")
    return None

def get_game_info(universe_id):
    url = f"https://games.roblox.com/v1/games/?universeIds={universe_id}"
    response = requests.get(url, timeout = 10)

    if response.status_code == 200:
        data = response.json()
        if data.get("data"):
           return data["data"][0]  # Return the first game info
    return None

def format_game_info(raw):
    if not raw:
        return None

    creator = raw.get("creator") or {}
    description = raw.get("description") or "No description available."
    if len(description) > 200:
        description = description[:200] + "..."  # Truncate description if too long

    updated = raw.get("updated", "")
    updated_date = updated[:10] if len(updated) >= 10 else "Unknown"
    #takes date unless length is less than 10, since it can't return YYYY-MM-DD

    path = raw.get("canonicalUrlPath")
    root_place_id = raw.get("rootPlaceId")
    url = f"https://www.roblox.com{path}" if path else (
        f"https://www.roblox.com/games/{root_place_id}" if root_place_id else None
    )

    #returns a dictionary with the formatted relevant game info
    return {
        "name": raw.get("name", "Unknown Experience"),
        "description": description,
        "creator": creator.get("name", "Unknown"),
        "creator_type": creator.get("type", "Unknown"),
        "verified": bool(creator.get("hasVerifiedBadge")),
        "playing": raw.get("playing", 0),
        "visits": raw.get("visits", 0),
        "favorites": raw.get("favoritedCount", 0),
        "max_players": raw.get("maxPlayers", 0),
        "genre": raw.get("genre_l2") or raw.get("genre") or "N/A",
        "updated": updated_date,
        "universe_id": raw.get("id"),
        "place_id": root_place_id,
        "url": url,
    }