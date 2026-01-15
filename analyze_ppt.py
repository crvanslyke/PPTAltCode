import argparse
import os
import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from PIL import Image
import io
from vision_model import VisionModel

def process_presentation(input_path, output_path):
    print(f"Opening presentation: {input_path}")
    prs = Presentation(input_path)
    
    # Initialize model once
    try:
        vm = VisionModel()
    except Exception as e:
        print(f"Failed to load Vision Model: {e}")
        import traceback
        traceback.print_exc()
        return

    slide_count = len(prs.slides)
    print(f"Found {slide_count} slides.")
    
    images_processed = 0

    for i, slide in enumerate(prs.slides):
        print(f"Processing Slide {i+1}...")
        
        # 1. Extract Slide Text Context
        slide_text_elements = []
        if slide.shapes.title and slide.shapes.title.text:
            slide_text_elements.append(f"Title: {slide.shapes.title.text}")
            
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text.strip():
                # Avoid duplicating the title if we already grabbed it
                if shape == slide.shapes.title:
                    continue
                # Limit text length to avoid confusing the model with too much noise
                text = shape.text.strip().replace('\n', ' ')
                if len(text) > 5: # minimalist filter
                    slide_text_elements.append(text)
        
        slide_context = " | ".join(slide_text_elements)
        if slide_context:
            print(f"  > Context found: {slide_context[:60]}...")

        # 2. Process Images
        for shape in slide.shapes:
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                # Check image processing logic...
                image_bytes = shape.image.blob
                image_stream = io.BytesIO(image_bytes)
                try:
                    pil_image = Image.open(image_stream)
                    
                    # Generate description with context
                    print(f"  > Generating alt text for image on Slide {i+1}...")
                    description = vm.generate_description(pil_image, slide_context)
                    print(f"    Desc: {description[:50]}...")
                    
                    # Set Alt Text
                    shape._element._nvXxPr.cNvPr.attrib['descr'] = description
                    images_processed += 1
                    
                except Exception as e:
                    print(f"  ! Error processing image on Slide {i+1}: {e}")
                    import traceback
                    traceback.print_exc()

    print(f"Saving output to: {output_path}")
    prs.save(output_path)
    print(f"Done! Processed {images_processed} images.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Alt Text for PowerPoint images.")
    parser.add_argument("input", help="Path to input .pptx file")
    parser.add_argument("output", help="Path to output .pptx file")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        sys.exit(1)
        
    process_presentation(args.input, args.output)
