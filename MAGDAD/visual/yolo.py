import cv2
import numpy as np

# Load YOLOv3 weights, configuration, and COCO class names
weights_path = "yolov3.weights"
config_path = "yolov3.cfg"
names_path = "coco.names"

# Load the COCO class names
with open(names_path, "r") as f:
    class_names = f.read().strip().split("\n")

# Load the YOLOv3 model
net = cv2.dnn.readNetFromDarknet(config_path, weights_path)
net2 = cv2.dnn.readNet("darknet", config_path, weights_path)
net - cv2.dnn.read

# Set the model to use CPU or CUDA if available (comment if only CPU is used)
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)

# Load the input image
image = cv2.imread("sample.jpg")  # Replace 'sample.jpg' with your image file path
(height, width) = image.shape[:2]

# Create a blob from the input image
blob = cv2.dnn.blobFromImage(image, scalefactor=1/255.0, size=(608, 608), swapRB=True, crop=False)
net.setInput(blob)

# Get the output layer names
layer_names = net.getLayerNames()
output_layer_names = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]

# Perform forward pass to get output from the output layers
layer_outputs = net.forward(output_layer_names)

# Initialize lists to hold the bounding boxes, confidences, and class IDs
boxes = []
confidences = []
class_ids = []

# Loop over each output layer's detections
for output in layer_outputs:
    for detection in output:
        scores = detection[5:]  # Get the scores for all classes
        class_id = np.argmax(scores)  # Get the class ID with the highest score
        confidence = scores[class_id]  # Get the highest score (confidence)

        if confidence > 0.5:  # Filter out low confidence detections
            # Scale the bounding box back to the size of the image
            box = detection[0:4] * np.array([width, height, width, height])
            (centerX, centerY, box_width, box_height) = box.astype("int")

            # Get the top-left corner coordinates
            x = int(centerX - (box_width / 2))
            y = int(centerY - (box_height / 2))

            # Save the box, confidence, and class ID
            boxes.append([x, y, int(box_width), int(box_height)])
            confidences.append(float(confidence))
            class_ids.append(class_id)

# Apply Non-Maxima Suppression to suppress weak and overlapping bounding boxes
indices = cv2.dnn.NMSBoxes(boxes, confidences, score_threshold=0.5, nms_threshold=0.4)

# Draw the bounding boxes and class labels on the image
for i in indices.flatten():
    (x, y) = (boxes[i][0], boxes[i][1])
    (w, h) = (boxes[i][2], boxes[i][3])

    color = (0, 255, 0)  # Green color for bounding box
    cv2.rectangle(image, (x, y), (x + w, y + h), color, 2)
    text = f"{class_names[class_ids[i]]}: {confidences[i]:.2f}"
    cv2.putText(image, text, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

# Show the output image
cv2.imshow("YOLO Object Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()