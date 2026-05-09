import aiohttp
import asyncio

API = "[api.open-notify.org](http://api.open-notify.org/iss-now.json)"

async def iss_stream():
    while True:
        async with aiohttp.ClientSession() as s:
            async with s.get(API) as r:
                d = await r.json()

        pos = d["iss_position"]
        yield [{
            "type": "iss",
            "lat": float(pos["latitude"]),
            "lon": float(pos["longitude"])
        }]

        await asyncio.sleep(2)
