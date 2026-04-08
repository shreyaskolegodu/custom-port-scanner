import socket
import threading
import time
from queue import Queue

# Config
TIMEOUT = 1
MAX_THREADS = 100

results = []
lock = threading.Lock()


def grab_banner(sock, port):
    try:
        # HTTP detection
        if port == 80 or port == 8080:
            sock.send(b"GET / HTTP/1.1\r\nHost: test\r\n\r\n")

        banner = sock.recv(1024).decode(errors="ignore").strip()

        if "HTTP" in banner:
            return "HTTP Service"
        elif "SSH" in banner:
            return "SSH Service"
        elif "FTP" in banner:
            return "FTP Service"
        else:
            return banner[:50] if banner else "Unknown Service"

    except:
        return "No banner"


def scan_port(target, port, retries=2):
    attempt = 0

    while attempt <= retries:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(TIMEOUT)

            result = sock.connect_ex((target, port))

            if result == 0:
                banner = grab_banner(sock, port)
                with lock:
                    results.append((port, "OPEN", banner))
                sock.close()
                return

            sock.close()

        except:
            pass

        attempt += 1
        time.sleep(0.01)  # small delay for stability


def worker(target, queue):
    while not queue.empty():
        port = queue.get()
        scan_port(target, port)
        queue.task_done()


def run_scan(target, start_port, end_port):
    global results
    results = []

    queue = Queue()

    # Fill queue
    for port in range(start_port, end_port + 1):
        queue.put(port)

    threads = []

    # Create worker threads
    for _ in range(MAX_THREADS):
        t = threading.Thread(target=worker, args=(target, queue))
        t.start()
        threads.append(t)

    # Wait for completion
    queue.join()

    # Return sorted results (only OPEN ports stored)
    return sorted(results, key=lambda x: x[0])


# Sequential version (for performance comparison)
def sequential_scan(target, start_port, end_port):
    global results
    results = []

    for port in range(start_port, end_port + 1):
        scan_port(target, port)

    return sorted(results, key=lambda x: x[0])