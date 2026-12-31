"""Take one photo with a camera on the CSI connector.

Run on a Raspberry Pi with python3-picamera2: python3 capture_photo.py
"""

from picamera2 import Picamera2


def main():
    """Start the camera, save photo.jpg and stop."""
    camera = Picamera2()
    camera.configure(camera.create_still_configuration())
    camera.start()
    try:
        camera.capture_file("photo.jpg")
        print("saved photo.jpg")
    finally:
        camera.stop()


if __name__ == "__main__":
    main()
