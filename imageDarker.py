import base64
from PIL import Image, ImageEnhance
import io

def darken_image(input_base64, darken_factor=0.7):
    try:
        # Decode base64 input
        image_data = base64.b64decode(input_base64)
        
        # Open the image from bytes
        with Image.open(io.BytesIO(image_data)) as img:
            # Reduce brightness by 30%
            enhancer = ImageEnhance.Brightness(img)
            darkened_img = enhancer.enhance(darken_factor)
            
            # Save to a byte buffer
            buffer = io.BytesIO()
            darkened_img.save(buffer, format="PNG")
            
            # Encode darkened image to base64
            darkened_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return {"status": "success", "darkened_image": darkened_base64}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
