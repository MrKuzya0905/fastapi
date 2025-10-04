import time
import asyncio

start_time = time.time()

def do_task(i):
    print(f"Task {i} started")
    time.sleep(1)
    print(f"Task {i} completed in {time.time() - start_time:.2f} seconds")

async def do_task_async(i):
    print(f"Task {i} started")
    await asyncio.sleep(1) 
    print(f"Task {i} completed in {time.time() - start_time:.2f} seconds")

async def main():
    tasks = []
    for i in range(5):
        tasks.append(asyncio.create_task(do_task_async(i)))
    await asyncio.gather(*tasks)

asyncio.run(main())
