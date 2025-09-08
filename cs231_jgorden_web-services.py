#!/usr/local/bin/python3

"""
This script dynamically finds an available port number above 1024 by binding a
 socket to an arbitrary port, letting the operating system assign it. When it
 receives a request, it returns the current date.

To verify if the service is running, open a second terminal window and run:
 curl http://localhost:<port>, replacing <port> with the actual port number.
"""

import http.server
import socket
import subprocess


class DateHandler(http.server.BaseHTTPRequestHandler):
    """
    Handles GET requests by returning the current date in RFC 3339 format.

    This class inherits from http.server.BaseHTTPRequestHandler and overrides
    the do_GET method to provide custom handling for GET requests.
    """

    def do_GET(self):
        # Run 'date -R' to get the date in RFC 3339 format
        result = subprocess.run(['date', '-R'],
                 capture_output=True, text=True, shell=True)

        # Extract and clean the date string
        date_str = result.stdout.strip()

        # Standard HTTP response setup
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()

        # Send the date string as the response body
        self.wfile.write(date_str.encode('utf-8'))


def find_available_port():
    # Create a socket object and manage its to ensure it's properly closed
    with socket.socket() as sock:
        # Bind the socket to an available port;
        # 0 makes the OS choose a random unused port
        sock.bind(('', 0))
        # Retrieve the port number assigned by the OS and return it
        return sock.getsockname()[1]


if __name__ == '__main__':
    port = find_available_port()
    print(
        f"Server is running on port {port}.\nTo see the date open a second "
        f"terminal and run:\ncurl http://localhost:{port}\nCTRL-C to quit.")

    server_address = ('', port)
    httpd = http.server.HTTPServer(server_address, DateHandler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer is shutting down.")
        httpd.server_close()