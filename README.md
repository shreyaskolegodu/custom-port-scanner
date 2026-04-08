# Port Scanner with Service Detection

This project is a simple client-server port scanner built with Python sockets and SSL/TLS. The server performs the scan, and the client collects user input and displays results.

## Features

- TCP port scanning
- Multi-threaded scanning
- Basic banner grabbing
- SSL/TLS encrypted client-server communication
- Hostname resolution on the client side

## Project Files

- `server.py` starts the SSL server on port `9999` and runs scans on request
- `client.py` prompts for a target and port range, then sends the request to the server
- `scanner.py` contains the threaded and sequential scanning logic
- `performance_test.py` compares sequential vs concurrent scanning

## Setup

The server expects a certificate and private key in the project root:

- `ssl_cert.pem`
- `ssl_key.pem`

If you do not already have them, generate a self-signed certificate pair with OpenSSL:

```bash
openssl req -x509 -newkey rsa:2048 -keyout ssl_key.pem -out ssl_cert.pem -days 365 -nodes
```

## Run

Start the server first:

```bash
python3 server.py
```

In a second terminal, start the client:

```bash
python3 client.py
```

You will be prompted for:

- target IP address or hostname
- start port
- end port

The client resolves hostnames before sending the request.

## Example

Scan `127.0.0.1` across ports `1` to `1000`.

## Performance

The scanner uses up to `100` worker threads with a `1` second timeout per port. The threaded version is intended to be noticeably faster than the sequential version for larger ranges.

## Notes

- The server listens on `0.0.0.0:9999`
- Only open ports are returned in the final result list
- Banner detection is basic and depends on the response received from the service
