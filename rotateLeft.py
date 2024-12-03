import sys
import base64
from PIL import Image
import io

def rotate_image_left(input_base64):
    try:
        # Decode base64 input
        image_data = base64.b64decode(input_base64)
        
        # Open the image from bytes
        with Image.open(io.BytesIO(image_data)) as img:
            # Rotate 90 degrees to the left (counter-clockwise)
            rotated_img = img.rotate(90, expand=True)
            
            # Save to a byte buffer
            buffer = io.BytesIO()
            rotated_img.save(buffer, format="PNG")
            
            # Encode rotated image to base64
            rotated_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return {"status": "success", "rotated_image": rotated_base64}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}