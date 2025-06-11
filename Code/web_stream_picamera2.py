#!/usr/bin/env python3
"""
File: web_stream_picamera2.py
Author: William Loring
Created on: 2025-06-10
History

Description: A simple web streaming server using Picamera2 with MJPEG encoding.

From the Raspberry Pi Picamera2 examples, this script sets up a web
server that streams video from the camera using MJPEG encoding.
It allows users to view the live camera feed in a web browser.
This is the same as mjpeg_server.py, but uses the h/w MJPEG encoder.
https://github.com/raspberrypi/picamera2/blob/main/examples/mjpeg_server_2.py
"""
import io  # For handling input/output streams
import logging  # For logging messages and errors
import socketserver  # For creating network servers
from http import server  # For creating HTTP servers
from threading import Condition  # For synchronizing threads

# Import the Picamera2 library for camera control
from picamera2 import (
    Picamera2,
)
from picamera2.encoders import MJPEGEncoder
from picamera2.outputs import FileOutput

# This is the HTML page that will be shown in the browser
PAGE = """\
<html>
<head>
<title>Mars Rover Streaming</title>
</head>
<body>
<h1>Streaming</h1>
<img src="stream.mjpg" width="640" height="480" style="transform: rotate(180deg);"/>
</body>
</html>
"""

# Set the frame rate for the camera
FRAME_RATE = 15


# ------------------------ STREAMING OUTPUT -------------------------------- #
class StreamingOutput(io.BufferedIOBase):
    """This class handles the output of the camera frames
    and notifies the streaming handler when a new frame is available."""

    def __init__(self):
        # This will store the latest frame
        self.frame = None
        # This is used to notify when a new frame is available
        self.condition = Condition()

    def write(self, buf):
        # Lock the condition so only one thread can access at a time
        with self.condition:
            # Save the new frame
            self.frame = buf
            # Notify all waiting threads that a new frame is ready
            self.condition.notify_all()


# ------------------------ STREAMING HANDLER ------------------------------- #
class StreamingHandler(server.BaseHTTPRequestHandler):
    """This section handles HTTP requests for the streaming server."""

    def do_GET(self):
        if self.path == "/":  # If the user goes to the root URL
            self.send_response(301)  # Send a redirect response
            self.send_header(
                "Location", "/index.html"
            )  # Redirect to /index.html
            self.end_headers()
        elif self.path == "/index.html":  # If the user requests the main page
            content = PAGE.encode("utf-8")  # Convert the HTML page to bytes
            self.send_response(200)  # Send an OK response
            self.send_header(
                "Content-Type", "text/html"
            )  # Tell the browser it's HTML
            self.send_header(
                "Content-Length", len(content)
            )  # Tell the browser the length
            self.end_headers()
            self.wfile.write(content)  # Send the HTML page to the browser
        elif (
            self.path == "/stream.mjpg"
        ):  # If the user requests the video stream
            self.send_response(200)  # Send an OK response
            self.send_header("Age", 0)  # No age for the stream
            self.send_header(
                "Cache-Control", "no-cache, private"
            )  # Don't cache the stream
            self.send_header("Pragma", "no-cache")  # Don't cache the stream
            self.send_header(
                "Content-Type", "multipart/x-mixed-replace; boundary=FRAME"
            )  # Tell the browser this is a multipart stream
            self.end_headers()
            try:
                while True:  # Keep sending frames forever
                    with output.condition:  # Wait for a new frame
                        output.condition.wait()
                        frame = output.frame  # Get the latest frame
                    self.wfile.write(b"--FRAME\r\n")  # Start a new frame
                    self.send_header(
                        "Content-Type", "image/jpeg"
                    )  # Tell the browser it's a JPEG image
                    self.send_header(
                        "Content-Length", len(frame)
                    )  # Tell the browser the size
                    self.end_headers()
                    self.wfile.write(frame)  # Send the image data
                    self.wfile.write(b"\r\n")  # End of frame
            except Exception as e:  # If something goes wrong
                logging.warning(
                    "Removed streaming client %s: %s",
                    self.client_address,
                    str(e),
                )
        else:  # If the user requests something else
            self.send_error(404)  # Send a "not found" error
            self.end_headers()


# ------------------------ STREAMING SERVER -------------------------------- #
class StreamingServer(socketserver.ThreadingMixIn, server.HTTPServer):
    """This section creates a threaded HTTP server
    to handle multiple streaming requests."""

    # Allow the server to reuse the address
    allow_reuse_address = True
    # Use daemon threads so the server will exit when the main program exits
    daemon_threads = True


# Create a Picamera2 object
picam2 = Picamera2()
# Set the camera resolution
picam2.configure(picam2.create_video_configuration(main={"size": (640, 480)}))
# Set the camera frame rate
picam2.set_controls({"FrameRate": {FRAME_RATE}})

# Create the output object to handle frames
output = StreamingOutput()

# Start recording and streaming
picam2.start_recording(MJPEGEncoder(), FileOutput(output))

try:
    # Listen on all network interfaces, port 8000
    address = ("", 8000)
    #
    # logging.basicConfig(level=logging.INFO)  # Set up logging
    # logging.info("Starting streaming server...")

    # Create the server object with the specified address and handler
    server = StreamingServer(address, StreamingHandler)
    # Start the server and keep it running
    server.serve_forever()
    print("Streaming started on http://<your-ip>:8000/")  # Notify the user

except KeyboardInterrupt:
    print("Streaming stopped by user")

finally:
    # Stop the camera recording when done
    picam2.stop_recording()
