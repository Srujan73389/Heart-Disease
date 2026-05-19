# SECTION HEADING: Concurrency Benchmarking and GIL Analysis
"""
Concurrency Analysis and GIL (Global Interpreter Lock)

What is the GIL?
The Global Interpreter Lock (GIL) is a mutex in CPython that protects access to Python objects,
preventing multiple threads from executing Python bytecodes at once. This lock is necessary mainly
because CPython's memory management is not thread-safe.

Why does it exist?
It simplifies CPython implementation and makes single-threaded programs faster. However, it prevents
true parallel execution of Python code in multi-threaded environments, especially for CPU-bound tasks.

Threading vs Multiprocessing vs Asyncio:
- Threading: Best for I/O-bound tasks (e.g., downloading files, reading databases). Threads share the same memory space, but due to the GIL, they don't provide speedup for CPU-bound tasks.
- Multiprocessing: Best for CPU-bound tasks (e.g., heavy math, model training). It creates separate processes, each with its own Python interpreter and memory space, effectively bypassing the GIL.
- Asyncio: Best for concurrent I/O-bound tasks where we want lightweight concurrent code without the overhead of OS threads.

Observed Execution Bottlenecks:
In our benchmark, the CPU-bound task (heavy math) will show no significant speedup (and potentially slowdown) with threading due to context switching and the GIL. However, multiprocessing will show a near-linear speedup proportional to the number of cores.

Recommendations for Production:
1. For data preprocessing and ML model training (CPU-bound), use multiprocessing or distributed frameworks like Ray/Dask.
2. For API calls, web scraping, or file I/O (I/O-bound), use threading or asyncio.
"""

import time
import json
import threading
import multiprocessing
import concurrent.futures
import os
from typing import Callable, List, Tuple

def heavy_computation() -> int:
    """A CPU-bound task to simulate heavy data processing."""
    total = 0
    for i in range(5 * 10**6):
        total += i
    return total

def sequential_approach(num_tasks: int) -> float:
    start = time.perf_counter()
    results = [heavy_computation() for _ in range(num_tasks)]
    return time.perf_counter() - start

def threading_approach(num_tasks: int) -> float:
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(heavy_computation) for _ in range(num_tasks)]
        for f in concurrent.futures.as_completed(futures):
            f.result()
    return time.perf_counter() - start

def multiprocessing_approach(num_tasks: int) -> float:
    start = time.perf_counter()
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(heavy_computation) for _ in range(num_tasks)]
        for f in concurrent.futures.as_completed(futures):
            f.result()
    return time.perf_counter() - start

def run_benchmarks() -> None:
    num_tasks = 10
    print(f"Running benchmarks with {num_tasks} tasks...")
    
    seq_time = sequential_approach(num_tasks)
    print(f"Sequential Time: {seq_time:.2f}s")
    
    thread_time = threading_approach(num_tasks)
    print(f"Threading Time: {thread_time:.2f}s")
    
    mp_time = multiprocessing_approach(num_tasks)
    print(f"Multiprocessing Time: {mp_time:.2f}s")
    
    results = {
        "Sequential": seq_time,
        "Threading": thread_time,
        "Multiprocessing": mp_time
    }
    
    print("\nComparison Table:")
    print(f"{'Approach':<20} | {'Time (s)':<10}")
    print("-" * 33)
    for approach, t in results.items():
        print(f"{approach:<20} | {t:<10.2f}")
        
    if not os.path.exists('results'):
        os.makedirs('results')
    with open('results/concurrency_benchmark.json', 'w') as f:
        json.dump(results, f, indent=4)

if __name__ == '__main__':
    run_benchmarks()
