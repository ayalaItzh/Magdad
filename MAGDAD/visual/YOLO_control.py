#imports
import cv2
import numpy as np
from ultralytics import YOLO


#load yolo - pay attention to model size. n/s or other
model = YOLO("yolo11n-seg.pt")

#run inference on image
img_results = model("input.jpg", classes=[0], conf=0.2)
res = img_results[0]

# save image
res.save("output_annotated.jpg")

# Source - https://stackoverflow.com/a/76897980
# Posted by hanna_liavoshka, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-10, License - CC BY-SA 4.0

# define the model

# get the model names list
names = model.names
# get the 'car' class id
person_id = list(names)[list(names.values()).index('person')]
# count 'car' objects in the results
res[0].boxes.cls.tolist().count(person_id)


print("person count")
print(res.boxes.cls.tolist().count(person_id))
print(" ")
boxes = res.boxes
print(res.orig_shape)
for box in boxes:
    print(box.xyxy)
    print(box.xywh)
    print(" ")


def

