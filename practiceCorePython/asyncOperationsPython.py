# Sync vs Async (Mental Model)
# Concept	    Python Async	Node.js
# Event Loop	asyncio	        libuv
# async fn	    async def	    async function
# await      	await	        await
# Promise	    coroutine	    Promise

import asyncio

async def hello():
    print("Hello")

# ⚠️ Calling async function directly does NOTHING.

# You must run it in event loop:
asyncio.run(hello())

#await keyword
async def task():
    await asyncio.sleep(2)
    print("Done")
#this above is equivalent to->await new Promise(res => setTimeout(res, 2000))

# await task()
asyncio.run(task())

#Multiple async tasks
#method1->sequential ->slow
# await task1()
# await task2()

#method2->concurrent ,fast
# await asyncio.gather(task1(),task2()) like->await Promise.all([task1(), task2()])

#example
async def fetch_user():
    await asyncio.sleep(2)
    return "User"

async def fetch_orders():
    await asyncio.sleep(2)
    return "Orders"

async def main():
    user, orders = await asyncio.gather(
        fetch_user(),
        fetch_orders()
    )
    print(user, orders)

asyncio.run(main())

#async +error handling
async def fetch_user():
    await asyncio.sleep(2)
    return "User"

async def fetch_orders():
    await asyncio.sleep(2)
    return "Orders"

async def main():
    user, orders = await asyncio.gather(
        fetch_user(),
        fetch_orders()
    )
    print(user, orders)

asyncio.run(main())


