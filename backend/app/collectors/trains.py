import aiohttp
import asyncio

API = "[api.amtrak.com](https://api.amtrak.com/v2/trains)"

async def train_stream():
    while True:
        async with aiohttp.ClientSession() as s:
            async with s.get(API) as r:
                trains = await r.json()

        objs = []
        for t in trains:
            objs.append({
                "type": "train",
                "id": t["id"],
                "lat": t["lat"],
                "lon": t["lon"],
                "speed": t["speed"],
                "route": t["route"]
            })

        yield objs
        await asyncio.sleep(15)
