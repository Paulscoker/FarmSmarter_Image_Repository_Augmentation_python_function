import base64
from PIL import Image, ImageEnhance
import io

def lighten_image(input_base64, lighten_factor=1.3):
    try:
        # Decode base64 input
        image_data = base64.b64decode(input_base64)
        
        # Open the image from bytes
        with Image.open(io.BytesIO(image_data)) as img:
            # Enhance brightness by 30%
            enhancer = ImageEnhance.Brightness(img)
            lightened_img = enhancer.enhance(lighten_factor)
            
            # Save to a byte buffer
            buffer = io.BytesIO()
            lightened_img.save(buffer, format="PNG")
            
            # Encode lightened image to base64
            lightened_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return {"status": "success", "lightened_image": lightened_base64}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
