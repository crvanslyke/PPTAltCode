from pptx import Presentation
from pptx.util import Inches
from PIL import Image, ImageDraw
import os

def create_test_presentation(filename="test.pptx"):
    prs = Presentation()
    slide_layout = prs.slide_layouts[5] # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Create valid image
    img_path = "test_image.png"
    img = Image.new('RGB', (200, 200), color = 'red')
    d = ImageDraw.Draw(img)
    d.text((10,10), "Hello World", fill=(255,255,0))
    d.rectangle([50, 50, 150, 150], outline="blue", width=5)
    img.save(img_path)
    
    # Add to slide
    left = top = Inches(1)
    slide.shapes.add_picture(img_path, left, top)
    
    prs.save(filename)
    print(f"Created {filename} with one image.")

if __name__ == "__main__":
    create_test_presentation()
