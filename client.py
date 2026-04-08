import socket
import ssl
import json

SERVER_IP = "127.0.0.1"
PORT = 9999

def start_client():
    target = input("Enter target IP or hostname: ")
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))

    # Resolve hostname to IP (IMPORTANT FIX)
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Invalid IP address or hostname")
        return

    request = {
        "target": target_ip,   # send resolved IP
        "start_port": start_port,
        "end_port": end_port
    }

    # SSL context (self-signed cert)
    context = ssl._create_unverified_context()

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        secure_sock = context.wrap_socket(sock, server_hostname=SERVER_IP)

        try:
            secure_sock.connect((SERVER_IP, PORT))
        except ssl.SSLError:
            print("SSL connection failed")
            return
        except Exception as e:
            print(f"Connection failed: {e}")
            return

        secure_sock.send(json.dumps(request).encode())

        response = secure_sock.recv(65536).decode()
        results = json.loads(response)

        print("\n--- Scan Results ---")

        for port, status, banner in results:
            print(f"Port {port}: {status} | {banner}")

        print(f"\nTotal Open Ports: {len(results)}")

        secure_sock.close()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    start_client()