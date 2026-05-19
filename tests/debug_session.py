# SECTION HEADING: Debugging Session with pdb
"""
Debugging Session Walkthrough:
We intentionally introduce a bug in a data processing function and use pdb to find it.

Walkthrough of pdb commands:
1. `python tests/debug_session.py` to start.
2. Execution pauses at `breakpoint()` (or `pdb.set_trace()`).
3. Use `l` (list) to see the code around the current line.
4. Use `p data` (print) to inspect the value of the `data` variable. It's a string, but the function expects a list of numbers!
5. Use `n` (next) to step to the next line.
6. Use `s` (step) to step inside the function being called, if applicable.
7. Use `c` (continue) to run until the next breakpoint or exception.
8. Use `q` (quit) to exit the debugger.

Fix: We see the bug is that `process_data` was called with a string instead of a list of floats.
"""

import pdb

def buggy_process_data(data):
    # Intentionally buggy: expects list, gets string, causing type error in sum
    total = sum(data)
    return total / len(data)

def run_debugger():
    print("Starting debug session...")
    bad_input = "1, 2, 3, 4" # Bug: it's a string, not a list of ints
    
    # pdb.set_trace() # uncomment to run interactively
    # total = buggy_process_data(bad_input) # This will crash
    
    # FIXED VERSION:
    good_input = [1, 2, 3, 4]
    total = buggy_process_data(good_input)
    print(f"Fixed Output: {total}")

if __name__ == '__main__':
    run_debugger()
