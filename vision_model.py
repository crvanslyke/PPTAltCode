import mlx_vlm
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config
from PIL import Image
import copy

import traceback

class VisionModel:
    def __init__(self, model_path="mlx-community/llava-1.5-7b-4bit"):
        print(f"Loading model: {model_path}...")
        self.model, self.processor = load(model_path, trust_remote_code=True)
        self.config = load_config(model_path, trust_remote_code=True)
        
        # Patch for transformers issue where patch_size is None
        try:
            if hasattr(self.processor, "patch_size"):
                self.processor.patch_size = 14
            if hasattr(self.processor, "image_processor"):
                if not hasattr(self.processor.image_processor, "patch_size") or self.processor.image_processor.patch_size is None:
                    self.processor.image_processor.patch_size = 14
                if hasattr(self.processor.image_processor, "config"):
                    self.processor.image_processor.config.patch_size = 14
        except Exception as e:
            print(f"Warning: Could not patch processor: {e}")
            
        print("Model loaded successfully.")

    def generate_description(self, image: Image.Image, slide_context: str = ""):
        prompt = "Describe this image in detail suitable for alt text. Be concise but descriptive."
        if slide_context:
            prompt = f"Context from the presentation slide: '{slide_context}'.\n\n{prompt}"
            
        messages = [{"role": "user", "content": f"<image>\n{prompt}"}]
        
        # Format the prompt for Qwen2-VL/Instruct models
        # This handles the specific chat template requirements for VLMs
        formatted_prompt = apply_chat_template(
            self.processor, self.config, messages, add_generation_prompt=True
        )
        
        output = generate(
            self.model, 
            self.processor, 
            formatted_prompt,
            image,
            max_tokens=200, 
            verbose=False
        )
        return output.text.strip()

if __name__ == "__main__":
    # Test block
    try:
        vm = VisionModel()
        print("VisionModel initialized correctly.")
    except Exception as e:
        print(f"Error initializing VisionModel: {e}")
