# Port Scanner with Service Detection

A compact Python client-server port scanner with threaded scanning, basic banner grabbing, and SSL/TLS-protected communication between the client and server.

## Overview

The client collects a target and port range, resolves hostnames locally, and sends the request to the server. The server performs the scan with a worker-thread pool and returns only the open ports plus any banner text that could be captured.

## Features

- TCP port scanning across a user-supplied range
- Concurrent scanning with a worker queue
- Basic banner detection for common services
- SSL/TLS encrypted client-server communication
- Hostname resolution before submitting the scan request
- Sequential scan mode for comparison in the performance script

## Project Structure

- [client.py](client.py) starts the interactive client and prints scan results
- [server.py](server.py) exposes the SSL server and executes scan requests
- [scanner.py](scanner.py) contains the threaded and sequential scan logic
- [performance_test.py](performance_test.py) compares the two scanning approaches
- [README.md](README.md) documents setup and usage
- `ssl_cert.pem` and `ssl_key.pem` are the self-signed certificate pair used by the server

## Requirements

- Python 3.10 or newer
- OpenSSL, if you need to generate a new self-signed certificate pair

The application uses only the Python standard library, so there are no third-party packages to install.

## Setup

1. Clone the repository.
2. Ensure `ssl_cert.pem` and `ssl_key.pem` exist in the project root.
3. If you need to regenerate the certificate pair, run:

```bash
openssl req -x509 -newkey rsa:2048 -keyout ssl_key.pem -out ssl_cert.pem -days 365 -nodes
```

4. Verify the files are present before starting the server.

## Usage

Start the server in one terminal:

```bash
python3 server.py
```

Start the client in a second terminal:

```bash
python3 client.py
```

The client prompts for:

- Target IP address or hostname
- Start port
- End port

The hostname is resolved locally before the request is sent to the server.

## Example

To scan `127.0.0.1` from port `1` through `1000`, enter:

- Target: `127.0.0.1`
- Start port: `1`
- End port: `1000`

## Performance Test

Run the comparison script to measure sequential versus concurrent scanning:

```bash
python3 performance_test.py
```

The threaded scanner uses a fixed worker pool and a one-second socket timeout per port. It is intended to outperform the sequential version for larger ranges.

## Output

Results are returned as `Port | Status | Banner`. Only ports that are open are included in the final output.

## Troubleshooting

- Make sure the server is running before starting the client.
- If the client reports an SSL failure, regenerate the certificate pair and restart the server.
- If hostname resolution fails, confirm the target is reachable and the name is valid.
- Banner detection is best effort only; not every open service will return a banner.

## Security Note

The client uses an unverified SSL context because this project is designed for local testing with a self-signed certificate. Do not treat it as production-grade transport security.
