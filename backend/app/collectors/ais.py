import aiohttp
import asyncio

API = "[api.aishub.net](https://api.aishub.net/stations/broadcasts?format=json&key=YOUR_KEY)"

async def ais_stream():
    while True:
        async with aiohttp.ClientSession() as s:
            async with s.get(API) as r:
                data = await r.json()

        ships = []
        for v in data.get("ships", []):
            ships.append({
                "type": "ship",
                "mmsi": v["mmsi"],
                "lat": v["lat"],
                "lon": v["lon"],
                "cog": v.get("cog"),
                "sog": v.get("sog"),
                "name": v.get("name")
            })

        yield ships
        await asyncio.sleep(5)
