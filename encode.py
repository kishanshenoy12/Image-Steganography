import cv2
import numpy as np
from utils import to_binary

def encode(image_path, message, output_path):
    img = cv2.imread(image_path)
    message += "####"  # delimiter to mark end
    binary_msg = to_binary(message)
    
    idx = 0
    for row in img:
        for pixel in row:
            for channel in range(3):  # R, G, B
                if idx < len(binary_msg):
                    pixel[channel] = (int(pixel[channel]) & ~1) | int(binary_msg[idx])
                    idx += 1
    
    cv2.imwrite(output_path, img)
    print(f"Message encoded and saved to {output_path}")

if __name__ == "__main__":
    encode("sample_input.png", "Hello, World!", "encoded_output.png")