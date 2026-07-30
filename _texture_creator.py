from PIL import Image
import sys
import numpy as np

TEXSIZE = 64

img = Image.open(sys.argv[1])
img_output = Image.new('RGBA', (TEXSIZE,TEXSIZE))
pixels = img_output.load()



FILENAME_OUTPUT = sys.argv[2]
FILENAME_OUTPUT_PNG = sys.argv[3]

width, height = img.size

img = img.convert('RGBA')
img = img.resize((TEXSIZE,TEXSIZE))

pixel_buf = bytearray(TEXSIZE*TEXSIZE//2)

width, height = img.size

for y in range(height):
    for x in range(width):
        r, g, b, a = img.getpixel((x, y))
        r, g, b, a = round(r/255), round(g/255), round(b/255), round(a/255)
        color = (b << 3) | (g << 2) | (r << 1) | a
        addr_4bit = y * TEXSIZE + x
        addr_byte = addr_4bit//2
        addr_in_byte = addr_4bit%2
        # Внутри циклов вместо ваших условий if/else:
        if addr_in_byte == 0:
            # Старшие 4 бита (левый пиксель в паре)
            current_byte = pixel_buf[addr_byte]
            # Обнуляем старшую половину (& 0b00001111) и пишем новые данные
            pixel_buf[addr_byte] = (current_byte & 0x0F) | ((color & 0x0F) << 4)
            
        if addr_in_byte == 1:
            # Младшие 4 бита (правый пиксель в паре)
            current_byte = pixel_buf[addr_byte]
            # Обнуляем младшую половину (& 0b11110000) и пишем новые данные
            pixel_buf[addr_byte] = (current_byte & 0xF0) | (color & 0x0F)
        pixels[x, y] = (r*255,g*255,b*255,a*255)

img_output.save(FILENAME_OUTPUT_PNG)

with open(FILENAME_OUTPUT, "wb") as f:
    f.write(pixel_buf)
    f.close()



    



