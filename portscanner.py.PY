
import socket
import subprocess
import sys
from datetime import datetime

# Clear the terminal screen
subprocess.call("clear", shell=True)

# Ask for the target host
remoteServer = input("Enter a remote host to scan: ")

try:
    # Convert hostname into IP address
    remoteServerIP = socket.gethostbyname(remoteServer)

    # Display scanning information
    print("-" * 60)
    print("Scanning target:", remoteServerIP)
    print("-" * 60)

    # Record starting time
    t1 = datetime.now()

    try:
        # Scan ports 1 to 5000
        for port in range(1, 5001):

            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            # Set timeout
            sock.settimeout(0.5)

            # Check port connection
            result = sock.connect_ex((remoteServerIP, port))

            if result == 0:
                print("Port {}: Open".format(port))

            # Close socket
            sock.close()

    except KeyboardInterrupt:
        print("\nYou pressed Ctrl+C")
        sys.exit()

    # Record ending time
    t2 = datetime.now()

    # Calculate scanning time
    total = t2 - t1

    print("-" * 60)
    print("Scanning completed in:", total)
    print("-" * 60)

except socket.gaierror:
    print("Hostname could not be resolved.")

except socket.error:
    print("Could not connect to server.")
