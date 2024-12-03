import base64
import random
from PIL import Image
import io
import numpy as np

def add_salt_and_pepper_noise(input_base64, amount=0.02):
    """
    Adds salt and pepper noise to an image.
    
    :param input_base64: Base64 encoded image string.
    :param amount: Fraction of pixels to alter (default 2% of total pixels).
    :return: Dictionary containing status and the noisy image in base64 format.
    """
    try:
        # Decode base64 input
        image_data = base64.b64decode(input_base64)
        
        # Open the image from bytes
        with Image.open(io.BytesIO(image_data)) as img:
            # Convert to a NumPy array for pixel manipulation
            img_array = np.array(img)
            
            # Generate salt and pepper noise
            total_pixels = img_array.size // img_array.shape[-1]
            num_salt = int(amount * total_pixels / 2)
            num_pepper = int(amount * total_pixels / 2)
            
            # Add salt (white) pixels
            for _ in range(num_salt):
                x, y = random.randint(0, img_array.shape[0] - 1), random.randint(0, img_array.shape[1] - 1)
                img_array[x, y] = [255, 255, 255] if len(img_array.shape) == 3 else 255
            
            # Add pepper (black) pixels
            for _ in range(num_pepper):
                x, y = random.randint(0, img_array.shape[0] - 1), random.randint(0, img_array.shape[1] - 1)
                img_array[x, y] = [0, 0, 0] if len(img_array.shape) == 3 else 0
            
            # Convert back to an image
            noisy_img = Image.fromarray(img_array)
            
            # Save to a byte buffer
            buffer = io.BytesIO()
            noisy_img.save(buffer, format="PNG")
            
            # Encode noisy image to base64
            noisy_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            return {"status": "success", "noisy_image": noisy_base64}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
