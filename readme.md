# 🖼️ Image Steganography

Hide secret messages inside images using the **LSB (Least Significant Bit)** technique — invisibly and without distorting image quality.

---

## 👥 Team Members

| Name | SRN |
|------|-----|
| Krrish Singla    | PES1UG24AM141 |
| Kishan K Shenoy  | PES1UG24AM138 |
| Kishore V        | PES1UG24AM139 |
| Niranjan Sahukar | PES1UG24AM177 |

---

## 🛠️ Tech Stack

- **Python 3.x**
- **OpenCV (cv2)** — image reading and writing
- **NumPy** — pixel-level manipulation

---

## 📌 How It Works

Every image pixel has 3 color channels: **Red, Green, Blue**.  
Each channel stores a value from 0–255 (8 bits).

We replace the **least significant bit (LSB)** of each channel with one bit of the secret message.  
This change is **invisible to the human eye** but recoverable by the decoder.
---

## ⚙️ Setup

```bash
# Install dependencies
py -m pip install opencv-python numpy
```

---

## 🚀 Usage

### Encode (hide a message)
```bash
py encode.py
```
This reads `sample_input.png`, hides `"Hello, World!"` inside it, and saves `encoded_output.png`.

### Decode (reveal the message)
```bash
py decode.py
```
This reads `encoded_output.png` and prints the hidden message.

### Expected Output
---

## ⚠️ Challenges Overcome

1. **Avoiding visible image distortion** — using LSB ensures pixel changes are imperceptible
2. **Accurate binary conversion** — text is converted to 8-bit binary and reconstructed without errors
3. **Preventing data loss** — saved as `.png` (lossless) to avoid compression corrupting hidden bits
4. **uint8 overflow bug** — pixel values cast to `int` before bitwise operations to prevent overflow errors

---

## 📦 Deliverables

1. ✅ GitHub repository with complete code and instructions
2. ✅ Sample input and encoded output images
3. ✅ Python scripts for encoding and decoding hidden messages

---

## 📄 License

This project was built for academic purposes at PES University.
