import sys
from pathlib import Path

import cv2
import numpy as np
import sounddevice as sd
from deepaudiox import AudioClassifier, get_class_mapping_from_dir
from ultralytics import YOLO

video_channel = 0    # camera numbers start at 0
audio_device = None  # default audio input, or set its device number
audio_channel = 1    # channels on the audio input start at 1
sample_rate = 16000
clip_seconds = 2
alarm = "sigman" #who to find
frame_count = 10

folder = Path(__file__).parent
audio_folder = folder / "deepaudio-x"
checkpoint = audio_folder / "sound" / "checkpoint.pt"

clip_samples = clip_seconds * sample_rate
latest_clip = np.empty(0, dtype=np.float32)


def collect_audio(samples, frames, time, status):
    global latest_clip
    audio = np.append(latest_clip, samples[:, audio_channel - 1])
    latest_clip = audio[-clip_samples:].copy()


def aim():
    print("aim")


def run(source, live):
    yolo = YOLO(folder / "weights.pt")
    audio_model = None
   # if live:
    #    audio_model = AudioClassifier.from_checkpoint(str(checkpoint))
     #   classes = get_class_mapping_from_dir(str(audio_folder / "data"))

    camera = cv2.VideoCapture(source)
    last_clip = None
    detections = []
    aiming = False
    while True:
        success, frame = camera.read()
        result = yolo(frame, conf=0.2, verbose=False)[0]
        detections.append(len(result.boxes) > 0)
        if len(detections) > frame_count:
            detections.pop(0)

        majority = len(detections) == frame_count and sum(detections) > frame_count / 2
        if majority and not aiming:
            aim()
        aiming = majority

        clip = latest_clip
        if len(clip) < clip_samples or clip is last_clip:
            continue

        last_clip = clip
        result = audio_model.inference_on_waveform(clip, sample_rate, classes)
        print("audio confidence", round(result["final_posterior"], 2))

        if result["final_label"] == alarm:
            print("CODE RED")

    camera.release()


if __name__ == "__main__":
    with sd.InputStream(device=audio_device, channels=audio_channel,
                        samplerate=sample_rate, blocksize=sample_rate,
                        callback=collect_audio):
        run(video_channel, live=True)
