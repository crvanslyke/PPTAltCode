from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
import sys

def verify_alt_text(pptx_path):
    print(f"Verifying: {pptx_path}")
    prs = Presentation(pptx_path)
    count = 0
    
    for i, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                # Check for description
                try:
                    descr = shape._element._nvXxPr.cNvPr.attrib.get('descr', '')
                    print(f"Slide {i+1} Image Alt Text: '{descr}'")
                    if descr:
                        count += 1
                except Exception as e:
                    print(f"Error reading alt text: {e}")

    print(f"Found {count} images with alt text.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_result.py <pptx>")
    else:
        verify_alt_text(sys.argv[1])
