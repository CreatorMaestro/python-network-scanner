# Python Network Scanner

A simple command-line TCP port scanner written in Python.

This project was built to practice Python networking, TCP sockets, input validation, exception handling, and basic port scanning concepts.

The scanner allows a user to scan a single port, a custom range of ports, or a predefined list of common ports on an IPv4 address or hostname.

## Features

- Scan targets using an IPv4 address or hostname
- IPv4 address validation
- Hostname validation
- Single port scanning
- Custom port range scanning
- Common ports scanning
- TCP connection testing using Python sockets
- Detection of:
  - OPEN ports
  - CLOSED ports
  - TIMEOUT ports
- Common service identification
- Unknown port handling
- Scan summary
- Scan duration measurement
- Input validation
- Interactive CLI menu
- Help menu

## Common Ports

The scanner currently recognizes several commonly used services:

| Port | Service |
|------|---------|
| 21 | FTP |
| 22 | SSH |
| 23 | TELNET |
| 25 | SMTP |
| 53 | DNS |
| 80 | HTTP |
| 110 | POP3 |
| 143 | IMAP |
| 443 | HTTPS |

Ports that are not included in the service dictionary are displayed as `UNKNOWN`.

## How It Works

The scanner creates a TCP socket using: socket.socket(socket.AF_INET, socket.SOCK_STREAM)

`AF_INET` is used for IPv4 addresses, while `SOCK_STREAM` creates a TCP socket.

The result is classified as:

- `OPEN` — the TCP connection was successfully established.
- `CLOSED` — the connection was explicitly refused.
- `TIMEOUT` — no connection result was received within the configured timeout.

Each result is stored and displayed in a scan summary after the scan is completed.

## Scan Modes

### Single Port

Scans one specific TCP port.

Example:

Target: 8.8.8.8
Port: 80

### Port Range

Scans every TCP port between the selected start and end ports.

Example:

Start port: 20
End port: 100

### Common Ports

Scans a predefined list of commonly used ports:

21, 22, 23, 25, 53, 80, 110, 143, 443

## Example Output

========================================
          SCAN SUMMARY
========================================
OPEN PORTS: 2
- 53 DNS
- 443 HTTPS

CLOSED PORTS: 1
- 80 HTTP

TIMEOUT PORTS: 2
- 22 SSH
- 25 SMTP

SCAN TIME: 6.15 seconds

## Input Validation

The scanner validates:

- IPv4 address format
- IPv4 octet values
- Hostname characters
- Port numbers
- Port range limits (`1-65535`)
- Start and end port order
- Menu selections

Invalid input is rejected without terminating the program.

## Ethical Use

This project is intended for educational purposes and authorized network testing.

Only scan systems and networks that you own or have explicit permission to test.