import asyncio

sem = asyncio.Semaphore(2)

async def worker(i):
    async with sem:
        print(f"Task {i} running")
        await asyncio.sleep(2)
        print(f"Task {i} done")

async def main():
    tasks = [asyncio.create_task(worker(i)) for i in range(10)]
    await asyncio.gather(*tasks)

asyncio.run(main())