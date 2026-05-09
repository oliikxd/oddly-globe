import aiohttp
import asyncio

API = "[adsbexchange.com](https://adsbexchange.com/api/aircraft/v2/lat/0/lon/0/dist/40000)"

async def adsb_stream():
    while True:
        async with aiohttp.ClientSession() as s:
            async with s.get(API) as r:
                data = await r.json()

        planes = []
        for p in data.get("ac", []):
            planes.append({
                "type": "plane",
                "icao": p.get("hex"),
                "callsign": p.get("flight"),
                "lat": p.get("lat"),
                "lon": p.get("lon"),
                "alt": p.get("alt_baro"),
                "spd": p.get("gs"),
                "trk": p.get("track")
            })

        yield planes
        await asyncio.sleep(2)
