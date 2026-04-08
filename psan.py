import cv2
import mediapipe as mp
import numpy as np
from PIL import Image
import argparse
import os
import sys

class PrivacySanitizer:
    def __init__(self):
        self.mp_face_detection = mp.solutions.face_detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=1, min_detection_confidence=0.5
        )

    def strip_metadata(self, input_path, output_path):
        """Removes all EXIF metadata including GPS."""
        with Image.open(input_path) as img:
            data = list(img.getdata())
            image_without_exif = Image.new(img.mode, img.size)
            image_without_exif.putdata(data)
            image_without_exif.save(output_path, "JPEG", quality=95)
        return True

    def blur_faces(self, image_path):
        """Detects and blurs faces in the image."""
        image = cv2.imread(image_path)
        if image is None:
            return None
        
        height, width, _ = image.shape
        results = self.face_detection.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

        if results.detections:
            for detection in results.detections:
                bbox = detection.location_data.relative_bounding_box
                x, y, w, h = int(bbox.xmin * width), int(bbox.ymin * height), \
                             int(bbox.width * width), int(bbox.height * height)
                
                # Boundary checks
                x, y = max(0, x), max(0, y)
                w, h = min(w, width - x), min(h, height - y)

                # Extract and blur the face region
                face_roi = image[y:y+h, x:x+w]
                if face_roi.size > 0:
                    blurred_face = cv2.GaussianBlur(face_roi, (99, 99), 30)
                    image[y:y+h, x:x+w] = blurred_face

        return image

def main():
    parser = argparse.ArgumentParser(description="PrivacySanitizer: Clean photos for public sharing.")
    parser.add_argument("input", help="Path to input image or directory")
    parser.add_argument("--output", help="Output filename (default: sanitized_<input>)")
    parser.add_argument("--no-blur", action="store_true", help="Skip face blurring")
    parser.add_argument("--keep-metadata", action="store_true", help="Keep EXIF metadata")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: Path {args.input} not found.")
        sys.exit(1)

    sanitizer = PrivacySanitizer()
    
    # Process single file
    input_filename = os.path.basename(args.input)
    output_path = args.output or f"sanitized_{input_filename}"
    
    print(f"[*] Processing {input_filename}...")

    # Step 1: Strip metadata first (creates a temp clean file)
    if not args.keep_metadata:
        print("[+] Stripping metadata (GPS, device info)...")
        sanitizer.strip_metadata(args.input, output_path)
        work_file = output_path
    else:
        work_file = args.input

    # Step 2: Blur faces if requested
    if not args.no_blur:
        print("[+] Detecting and blurring faces...")
        processed_img = sanitizer.blur_faces(work_file)
        if processed_img is not None:
            cv2.imwrite(output_path, processed_img)
        else:
            print("Error: Could not process image for blurring.")

    print(f"[OK] Done! Sanitized image saved to: {output_path}")

if __name__ == "__main__":
    main()
