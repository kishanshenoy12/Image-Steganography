import cv2
from utils import to_binary

def decode(image_path):
    img = cv2.imread(image_path)
    binary_data = ""
    
    for row in img:
        for pixel in row:
            for channel in range(3):
                binary_data += str(pixel[channel] & 1)
    
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    message = ""
    for byte in all_bytes:
        message += chr(int(byte, 2))
        if message.endswith("####"):
            print("Decoded message:", message[:-4])
            return message[:-4]

if __name__ == "__main__":
    decode("encoded_output.png")