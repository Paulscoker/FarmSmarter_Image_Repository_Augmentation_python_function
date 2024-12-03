from flask import Flask, request, jsonify
from rotateLeft import rotate_image_left
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()
app = Flask(__name__)

@app.route('/rotate-image-left', methods=['POST'])
def rotate_image_endpoint():
    try:
        # Get JSON data from the request
        data = request.get_json()
        
        # Validate input
        if not data or 'base64_image' not in data:
            return jsonify({"status": "error", "message": "Missing base64_image parameter"}), 400
        
        input_base64 = data['base64_image']
        
        # Call the rotate_image function
        result = rotate_image_left(input_base64)
        
        if result["status"] == "error":
            return jsonify(result), 500
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
       app.run()
    # app.run(debug=True)

# if __name__ == "__main__":
#     port = int(os.environ.get('PORT', 5000))  # Get the port from the environment variable or default to 5000
#     app.run(debug=True, port=port)
