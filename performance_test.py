import time
from scanner import run_scan, sequential_scan

target = "scanme.nmap.org"
start_port = 1
end_port = 10  # keep manageable

print("Running Sequential Scan...")
start = time.time()
sequential_scan(target, start_port, end_port)
end = time.time()
print(f"Sequential Time: {end - start:.2f} seconds\n")

print("Running Concurrent Scan...")
start = time.time()
run_scan(target, start_port, end_port)
end = time.time()
print(f"Concurrent Time: {end - start:.2f} seconds")