from PIL import Image

# 1. Load image and ensure it's in RGB mode
try:
    img = Image.open('image.png').convert('RGB')
except FileNotFoundError:
    print("Error: 'image.png' not found. Make sure the script is in the same folder as the image.")
    exit()

# 2. Extract every unique color using a set
unique_colors = list(set(img.getdata()))

# 3. Sort by brightness (Luminance formula: 0.299R + 0.587G + 0.114B)
# This formula handles each color channel (0, 1, 2) separately to avoid errors
unique_colors.sort(key=lambda c: 0.299*c[0] + 0.587*c[1] + 0.114*c[2], reverse=True)

# 4. Generate the new palette image (1 pixel high, width = number of unique colors)
palette_img = Image.new('RGB', (len(unique_colors), 1))
palette_img.putdata(unique_colors)

# 5. Save and Scale up by 20x so you can actually see the colors
final_output = palette_img.resize((len(unique_colors) * 20, 40), resample=Image.NEAREST)
final_output.save('sorted_palette.png')

print(f"Success! {len(unique_colors)} unique colors saved to 'palette.png'.")
