import socket
import ssl
import json
import time
from scanner import run_scan

HOST = '0.0.0.0'
PORT = 9999


def handle_client(conn, addr):
    try:
        print(f"[LOG] Client connected: {addr}")

        data = conn.recv(4096).decode()

        # Handle empty / disconnected client
        if not data:
            print("[LOG] Empty request / client disconnected")
            return

        request = json.loads(data)

        target = request.get("target")
        start_port = request.get("start_port")
        end_port = request.get("end_port")

        print(f"[LOG] Scan request: {target}:{start_port}-{end_port}")

        # Performance measurement
        start_time = time.time()

        results = run_scan(target, start_port, end_port)

        end_time = time.time()
        print(f"[LOG] Scan completed in {end_time - start_time:.2f} seconds")

        conn.send(json.dumps(results).encode())

    except json.JSONDecodeError:
        print("[ERROR] Invalid JSON received")
        conn.send(b"Invalid request format")

    except Exception as e:
        print(f"[ERROR] {e}")
        try:
            conn.send(f"Error: {str(e)}".encode())
        except:
            pass

    finally:
        conn.close()
        print(f"[LOG] Connection closed: {addr}\n")


def start_server():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="ssl_cert.pem", keyfile="ssl_key.pem")

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((HOST, PORT))
    sock.listen(5)

    print(f"[INFO] Server running on port {PORT}...\n")

    while True:
        try:
            client_sock, addr = sock.accept()

            # Wrap with SSL
            secure_conn = context.wrap_socket(client_sock, server_side=True)

            # Handle each client (sequential handling is fine for your project)
            handle_client(secure_conn, addr)

        except ssl.SSLError as e:
            print(f"[SSL ERROR] {e}")

        except Exception as e:
            print(f"[ERROR] {e}")


if __name__ == "__main__":
    start_server()