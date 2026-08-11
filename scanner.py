import os
import socket
import time

services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS"
}

def menu():
    while True:
        print("="*40)
        print(" " * 10 +"PYTHON NETWORK SCANNER")
        print("="*40)

        print("1. Scan ports\n2. Help\n3. Exit")

        print("="*40)
        menu_choice = input("Choose an option:\t")

        if menu_choice == "1":
            target = get_target()
            ports = get_port_range()

            open_ports = []
            closed_ports = []
            timeout_ports = []

            start_time = time.time()

            for port in ports:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(3)

                try:
                    s.connect((target, port))
                    print(f"Port {port} {services.get(port, "UNKNOWN")}: OPEN")
                    open_ports.append(port)
                except ConnectionRefusedError:
                    print(f"Port {port} {services.get(port, "UNKNOWN")}: CLOSED")
                    closed_ports.append(port)
                except socket.timeout:
                    print(f"Port {port} {services.get(port, "UNKNOWN")}: TIMEOUT PORTS")
                    timeout_ports.append(port)
                finally:
                    s.close()

            end_time = time.time()
            scan_duration = round(end_time - start_time, 2)

            print("="*40)
            print(" " * 20 +"SCAN SUMMARY")
            print("="*40)
            print(f"OPEN PORTS: {len(open_ports)}")
            for open_port in open_ports:
                print(f"- {open_port} {services.get(open_port, 'UNKNOWN')}")

            print(f"CLOSED PORTS: {len(closed_ports)}")
            for closed_port in closed_ports:
                print(f"- {closed_port} {services.get(closed_port, 'UNKNOWN')}")

            print(f"TIMEOUT PORTS: {len(timeout_ports)}")
            for timeout_port in timeout_ports:
                print(f"- {timeout_port} {services.get(timeout_port, 'UNKNOWN')}")

            print(f'SCAN TIME: {scan_duration} seconds')

        elif menu_choice == "2":
            print("="*40)
            print(" " * 20 +"HELP")
            print("="*40)
            print("This scanner checks TCP ports on a target.")
            print("="*40)
            print("SCAN MODES:\n1. Single Port  - scan one specific port\n2. Port Range   - scan a range of ports\n3. Common Ports - scan commonly used ports")
            print("="*40)
            print("PORT STATES:\nOPEN - connection was successful\nCLOSED - connection was refused\nTIMEOUT - no response within the timeout")
            print("="*40)
            print("Valid ports: 1-65535")
            print("="*40)

            input("\nPress Enter to return to menu...")
            os.system("cls")
        elif menu_choice == "3":
            print("Thanks for using NETWORK SCANNER!")
            break
        else:
            print("Invalid option. Please choose 1, 2 or 3")

def get_target():
    while True:
        target_type = input("By how needs to be scanned?\n1. IP Address\n2. Hostname\nYour choice:\t")

        if target_type == "1":
            while True:
                ip_address = input("Type the IPv4 Address:\t").strip()
                octets = ip_address.split(".")

                if len(octets) != 4:
                    print("Invalid IPv4")
                    continue

                ip_is_valid = True

                for octet in octets:
                    try:
                        octet = int(octet)
                    except ValueError:
                        print("Invalid IPv4 address.")
                        ip_is_valid = False
                        break

                    if octet < 0 or octet > 255:
                        print("Invalid IPv4 address.")
                        ip_is_valid = False
                        break

                if ip_is_valid == False:
                    continue

                return ip_address
                
        elif target_type == "2":
            while True:
                hostname = input("Type the Hostname:\t").strip()

                hostname_is_valid = True            

                if hostname == "":
                    print("Hostname cannot be empty")
                    hostname_is_valid = False
                    continue

                for char in hostname:
                    if not (char == "." or char == "-" or char.isalpha() or char.isdigit()):
                        print("Hostname contains invalid characters")
                        hostname_is_valid = False
                        break

                if hostname_is_valid == False:
                    continue
                        
                return hostname
        else:
            print("Invalid option. Please choose 1 or 2")

def get_port_range():
    COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443]

    while True:
        print("="*40)
        print("Choose port scan mode")
        print("1. Single Port\n2. Port Range\n3. Common Ports")
        print("="*40)
        port_scan_mode = input("Choose an option:\t")

        if port_scan_mode == "1":
            port_choice = input("Enter port:\t")

            try:
                port_number = int(port_choice)
            except ValueError:
                print("Invalid port. Please enter a number")
                continue

            if port_number < 1 or port_number > 65535:
                print("Invalid port range")
                continue
            return [port_number]

        elif port_scan_mode == "2":
            start_port_choice = input("Enter start port:\t")

            try:
                start_port_number = int(start_port_choice)
            except ValueError:
                print("Invalid start port, please try again")
                continue

            end_port_choice = input("Enter end port:\t")

            try:
                end_port_number = int(end_port_choice)
            except ValueError:
                print("Invalid end port, please try again")
                continue

            if start_port_number < 1 or start_port_number > 65535:
                print("Start port must be between 1 and 65535")
                continue

            if end_port_number < 1 or end_port_number > 65535:
                print("End port must be between 1 and 65535")
                continue

            if start_port_number > end_port_number:
                print("Start port cannot be greater than end port")
                continue

            return list(range(start_port_number, end_port_number + 1))
            
        elif port_scan_mode == "3":
            return COMMON_PORTS
        else:
            print("Invalid option. Please choose 1, 2 or 3")

if __name__ == "__main__":
    menu()