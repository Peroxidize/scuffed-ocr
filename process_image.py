import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from PIL import Image

# Boundaries for cropping
x = 135
y = 905
width = 1406
height = 147

# Paths
WATCH_FOLDER = "/home/peroxidize/Pictures/Screenshots/ocr/processing"
OUTPUT_FOLDER = "/home/peroxidize/Pictures/Screenshots/ocr"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

class ImageHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            print(f"New image detected: '{event.src_path}'")
            self.process_image(event.src_path)

    def process_image(self, file_path):
        # Wait until file is fully written
        for i in range(10):
            if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
                try:
                    with Image.open(file_path) as img:
                        # Crop
                        crop_box = (x, y, x + width, y + height)
                        cropped_img = img.crop(crop_box)

                        # Save output
                        filename = os.path.basename(file_path)
                        output_path = os.path.join(OUTPUT_FOLDER, filename)
                        cropped_img.save(output_path)
                        print(f"Processed and moved to: '{output_path}'")

                        # Remove original
                        os.remove(file_path)
                        return

                except (OSError, IOError):
                    # File not ready yet
                    time.sleep(0.5)
            else:
                time.sleep(0.5)

        print(f"Failed to process '{file_path}' after multiple attempts.")

# Watchdog setup
observer = Observer()
observer.schedule(ImageHandler(), WATCH_FOLDER, recursive=False)
observer.start()

print(f"Watching folder: '{WATCH_FOLDER}' ... Press Ctrl+C to stop.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
observer.join()

