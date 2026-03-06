import time
import asyncio
import os
import sys

# Add JUNE to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'JUNE')))

from agents.file_agent import FileAgent

def create_test_file(path, size_mb):
    with open(path, "w") as f:
        f.write("A" * (size_mb * 1024 * 1024))

async def read_file_task(agent, path):
    # Currently sync
    if asyncio.iscoroutinefunction(agent.read_file):
        return await agent.read_file(path)
    else:
        return agent.read_file(path)

async def benchmark_concurrent_read(agent, path, iterations):
    start = time.perf_counter()
    tasks = [read_file_task(agent, path) for _ in range(iterations)]
    await asyncio.gather(*tasks)
    end = time.perf_counter()
    return end - start

async def main():
    agent = FileAgent()
    test_file = "test_large_file.txt"
    create_test_file(test_file, 10) # 10MB file

    iterations = 50
    print(f"Benchmarking {iterations} concurrent reads of a 10MB file...")

    duration = await benchmark_concurrent_read(agent, test_file, iterations)
    print(f"Total time: {duration:.4f}s")
    print(f"Average time per read: {duration/iterations:.4f}s")

    os.remove(test_file)

if __name__ == "__main__":
    asyncio.run(main())
