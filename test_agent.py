import asyncio
from app.agent import workflow

async def main():
    print("Testing Shipping Query...")
    res1 = await workflow.run("How much is standard shipping?")
    print(f"Agent: {res1}\n")
    print("-" * 40)
    print("Testing Unrelated Query...")
    res2 = await workflow.run("What is the meaning of life?")
    print(f"Agent: {res2}\n")

if __name__ == "__main__":
    asyncio.run(main())
