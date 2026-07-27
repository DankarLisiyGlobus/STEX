from PIL import Image
import sys
import numpy as np


img = Image.open(sys.argv[1])
img_output = Image.new('RGBA', (16,16))
pixels = img_output.load()



FILENAME_OUTPUT = sys.argv[2]
FILENAME_OUTPUT_PNG = sys.argv[3]

width, height = img.size

img = img.convert('RGBA')
img = img.resize((16,16))

pixel_buf = bytearray(128)

width, height = img.size

for y in range(height):
    for x in range(width):
        r, g, b, a = img.getpixel((x, y))
        r, g, b, a = round(r/255), round(g/255), round(b/255), round(a/255)
        print(r,g,b,a)
        color = r*0b1000 + g*0b0100 + b*0b0010 + a
        addr_4bit = y*16+x
        addr_byte = addr_4bit//2
        addr_in_byte = addr_4bit%2
        if addr_in_byte == 0:
            byte = pixel_buf[addr_byte]
            byte += color<<4
            pixel_buf[addr_byte] = byte
        if addr_in_byte == 1:
            byte = pixel_buf[addr_byte]
            byte += color
            pixel_buf[addr_byte] = byte
        pixels[x, y] = (r*255,g*255,b*255,a*255)

img_output.save(FILENAME_OUTPUT_PNG)

with open(FILENAME_OUTPUT, "wb") as f:
    f.write(pixel_buf)
    f.close()



    



