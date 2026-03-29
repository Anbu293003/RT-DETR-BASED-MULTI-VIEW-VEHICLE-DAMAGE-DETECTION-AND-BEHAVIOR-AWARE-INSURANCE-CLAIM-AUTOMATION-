import easyocr
import re

reader = easyocr.Reader(['en'])
ocr_result = reader.readtext('test.jpeg')

# Combine OCR text
all_text = " ".join([res[1] for res in ocr_result])

print("OCR TEXT:", all_text)

# 👉 Regex pattern
pattern = r'(\d+\.\d+)\s*([NS])\s+(\d+\.\d+)\s*([EW])'

match = re.search(pattern, all_text)

print("\n---- RESULT ----")

if match:
    lat = float(match.group(1))
    lat_dir = match.group(2)

    lon = float(match.group(3))
    lon_dir = match.group(4)

    # Convert based on direction
    if lat_dir == 'S':
        lat = -lat
    if lon_dir == 'W':
        lon = -lon

    print("✅ TRUE - Format Matched")
    print("Latitude:", lat)
    print("Longitude:", lon)

else:
    print("❌ FALSE - Format Not Matched")