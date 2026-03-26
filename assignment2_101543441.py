"""
Author: Keagan Cameron
Assignment: #2
Description: Port Scanner — A tool that scans a target machine for open network ports
Link for instructions: https://learn.georgebrown.ca/d2l/le/content/452043/viewContent/11087003/View TODO remove this link
"""

# TODO: Import the required modules (Step ii)
# socket, threading, sqlite3, os, platform, datetime
import socket
import threading
import sqlite3
import os
import platform

# TODO: Print Python version and OS name (Step iii)
print("Python Version: " + platform.python_version())
print("Operating System: " + platform.system())

# TODO: Create the common_ports dictionary (Step iv)
# Add a 1-line comment above it explaining what it stores

#this stores important/commonly used ports.
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Alt"
}

# TODO: Create the NetworkTool parent class (Step v)
# - Constructor: takes target, stores as private self.__target
# - @property getter for target
# - @target.setter with empty string validation
# - Destructor: prints "NetworkTool instance destroyed"
class NetworkTool:
    def __init__(self, target: str):
        self.target = target

    @property
    def target(self):
        return self.target

    @target.setter
    def target(self, value: str):
        if value == "":
            print("target value cannot be set because the variable passed in is empty")
        else:
            self.target = value

    def __del__(self):
        print("NetworkTool instance destroyed")

# Q3: What is the benefit of using @property and @target.setter?
# TODO: Your 2-4 sentence answer here... (Part 2, Q3)
# the @property is a decorator. it lets you to use the same name of a property, which allows you to reuse the name of the property.
# the @target.setter can allow you to do validation on incoming data.
# both of these allow for cleaner syntax aswell!.


# Q1: How does PortScanner reuse code from NetworkTool?
# TODO: Your 2-4 sentence answer here... (Part 2, Q1)dc

# TODO: Create the PortScanner child class that inherits from NetworkTool (Step vi)
class PortScanner(NetworkTool):
# - Constructor: call super().__init__(target), initialize self.scan_results = [], self.lock = threading.Lock()
    def __init__(self, target: str):
        super().__init__(target)
        self.scan_results = []
        self.lock = threading.Lock()
# - Destructor: print "PortScanner instance destroyed", call super().__del__()
    def __del__(self):
        print("PortScanner instance destroyed")
        super().__del__()
    def scan_port(self, port):
#     Q4: What would happen without try-except here?
            ## without the try, python will throw a whole bunch of complaints.
#     TODO: Your 2-4 sentence answer here... (Part 2, Q4)
        sock = None
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((self.target, port))
            service_name = common_ports[port] if port in common_ports else 'Unknown'
            status = "Open" if result == 0 else "Closed"
            print(f'Port: {port}, Status: {status}, Service: {service_name}')
            self.lock.acquire()
            self.scan_results.append((port, status, service_name))
            self.lock.release()
        except socket.error as e:
            print(f'Error: {e} ')
        finally:
            if sock:sock.close()

    def get_open_ports(self):
        return [port_info for port_info in self.scan_results if port_info[1] == 'Open']

#     Q2: Why do we use threading instead of scanning one port at a time?
#     TODO: Your 2-4 sentence answer here... (Part 2, Q2)

    def scan_range(self, start_port, end_port):
        threads = []
        for port in range(start_port, end_port + 1):
            t = threading.Thread(target=self.scan_port, args=(port,))
            threads.append(t)
        for t in threads:
            t.start()
        for t in threads:
            t.join()

# TODO: Create save_results(target, results) function (Step vii)
# - Connect to scan_history.db
# - CREATE TABLE IF NOT EXISTS scans (id, target, port, status, service, scan_date)
# - INSERT each result with datetime.datetime.now()
# - Commit, close
# - Wrap in try-except for sqlite3.Error


# TODO: Create load_past_scans() function (Step viii)
# - Connect to scan_history.db
# - SELECT all from scans
# - Print each row in readable format
# - Handle missing table/db: print "No past scans found."
# - Close connection


# ============================================================
# MAIN PROGRAM
# ============================================================
if __name__ == "__main__":
    pass
    # TODO: Get user input with try-except (Step ix)
    # - Target IP (default "127.0.0.1" if empty)
    # - Start port (1-1024)
    # - End port (1-1024, >= start port)
    # - Catch ValueError: "Invalid input. Please enter a valid integer."
    # - Range check: "Port must be between 1 and 1024."

    # TODO: After valid input (Step x)
    # - Create PortScanner object
    # - Print "Scanning {target} from port {start} to {end}..."
    # - Call scan_range()
    # - Call get_open_ports() and print results
    # - Print total open ports found
    # - Call save_results()
    # - Ask "Would you like to see past scan history? (yes/no): "
    # - If "yes", call load_past_scans()


# Q5: New Feature Proposal
# TODO: Your 2-3 sentence description here... (Part 2, Q5)
# Diagram: See diagram_studentID.png in the repository root
