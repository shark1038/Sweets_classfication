import os
import sys
import random
import json
MODEL_PATH = os.environ.get('YOLO_MODEL_PATH', "C:\\Users\\musha\\Downloads\\best (yolov82).pt")
def detect_sweets(image_path):
    try:
        from ultralytics import YOLO
        
        if os.path.exists(MODEL_PATH):
            model = YOLO(MODEL_PATH)
            print(f"Using YOLO model from {MODEL_PATH}")
            
            # Run detection
            results = model(image_path)
            detected_sweets = []
            
            for result in results:
                boxes = result.boxes
                
                for box in boxes:
                    class_id = int(box.cls[0])
                    sweet_name = model.names[class_id]
                    
                    coords = box.xywhn[0].tolist()  # Already normalized
                    confidence = float(box.conf[0])
                    
                    # Only include if confidence >= 0.50
                    if confidence >= 0.50:
                        detected_sweets.append({
                            "name": sweet_name,
                            "coords": coords,
                            "confidence": confidence
                        })
                        print(f"Detected {sweet_name} with confidence {confidence:.2f}")
                    else:
                        print(f"Ignored {sweet_name} with low confidence {confidence:.2f}")
            
            # Sort by confidence (highest first)
            detected_sweets.sort(key=lambda x: x["confidence"], reverse=True)
            return detected_sweets
        else:
            print(f"Model not found at {MODEL_PATH}. Using mock detection.")
            return mock_detect_sweets(image_path)
    except Exception as e:
        print(f"Error loading YOLO: {str(e)}. Using mock detection.")
        return mock_detect_sweets(image_path)

# Mock detection function
def mock_detect_sweets(image_path):
    """Generate mock detection data for testing (only confidence >= 0.50)"""
    print(f"Using mock detection for {image_path}")
    
    available_sweets = [
        "Agra Petha", "Badusha", "Bobbatlu", "White Kalakand", "Boondi Laddu",
        "Cham Cham Sweet", "Gulab Jamun", "Kaja", "Kaju Katli", "Kalakand",
        "Kova Puri", "Milk Badam Barfi", "Milk Mysore Pak", "Milk Peda",
        "Mothichoor Laddu", "Mysore Pak", "Rava Laddu", "Sununda"
    ]
    
    num_detections = random.randint(2, 5)
    detections = []
    
    try:
        import cv2
        img = cv2.imread(image_path)
        if img is not None:
            img_height, img_width = img.shape[:2]
            aspect_ratio = img_width / img_height
        else:
            aspect_ratio = 1.0
    except:
        aspect_ratio = 1.0
    
    regions = [
        (0.2, 0.2, 0.3, 0.3),o
        (0.2, 0.7, 0.3, 0.3),
        (0.7, 0.2, 0.3, 0.3),
        (0.7, 0.7, 0.3, 0.3),
        (0.5, 0.5, 0.4, 0.4)
    ]
    
    num_detections = min(num_detections, len(regions))
    random.shuffle(regions)
    
    for i in range(num_detections):
        sweet_name = random.choice(available_sweets)
        region = regions[i]
        region_x, region_y, max_width, max_height = region
        
        x_offset = random.uniform(-0.1, 0.1)
        y_offset = random.uniform(-0.1, 0.1)
        x = region_x + x_offset
        y = region_y + y_offset
        
        if aspect_ratio > 1:
            width = random.uniform(0.1, max_width)
            height = width / aspect_ratio * random.uniform(0.8, 1.2)
        else:
            height = random.uniform(0.1, max_height)
            width = height * aspect_ratio * random.uniform(0.8, 1.2)
        
        x = max(width/2, min(1-width/2, x))
        y = max(height/2, min(1-height/2, y))
        
        if i == 0:
            confidence = random.uniform(0.85, 0.98)
        elif i == 1:
            confidence = random.uniform(0.65, 0.84)
        else:
            confidence = random.uniform(0.35, 0.64)
        
        if confidence >= 0.50:
            detections.append({
                "name": sweet_name,
                "coords": [x, y, width, height],
                "confidence": confidence
            })
            print(f"Mock detection: {sweet_name} with confidence {confidence:.2f}")
        else:
            print(f"Mock detection (ignored): {sweet_name} with low confidence {confidence:.2f}")
    
    detections.sort(key=lambda x: x["confidence"], reverse=True)
    return detections

# Test the detection function
if __name__ == "__main__":
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        detections = detect_sweets(image_path)
        print(json.dumps(detections, indent=2))
    else:
        print("Usage: python detect.py <image_path>")
