# Port Scanner Project for the Final Exam 
# Author: Atajan Rozymuradov

import socket
from datetime import datetime

# Common ports to scan
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3389]

# Ask user for target IP
target = input("Enter target IP address: ")

print("\nStarting scan on:", target)
print("Time started:", datetime.now())
print("-" * 50)

# Create report file
report_file = open("scan_report.txt", "w")

report_file.write(f"Port Scan Report for {target}\n")
report_file.write(f"Scan Time: {datetime.now()}\n")
report_file.write("-" * 50 + "\n")

# Scan ports
for port in ports:
    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Prevent long waiting
    scanner.settimeout(1)

    result = scanner.connect_ex((target, port))

    if result == 0:
        status = "OPEN"
        print(f"Port {port}: OPEN")

        report_file.write(f"Port {port}: OPEN\n")

    else:
        status = "CLOSED"
        print(f"Port {port}: CLOSED")

        report_file.write(f"Port {port}: CLOSED\n")

    scanner.close()

print("-" * 50)
print("Scan completed.")
print("Results saved to scan_report.txt")

report_file.write("-" * 50 + "\n")
report_file.write("Scan completed.\n")

report_file.close()
