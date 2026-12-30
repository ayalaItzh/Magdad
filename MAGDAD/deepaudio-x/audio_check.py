import sys
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write

# Settings
DURATION = 10          # Recording length in seconds
OUTPUT_FILE = "camera_audio.wav"
KEYWORD = "camera"     # Substring to match your camera's mic (or try "usb" / "webcam")


def find_camera_device(keyword: str):
    devices = sd.query_devices()
    print("Available audio input devices:")
    matched_idx = None

    for idx, dev in enumerate(devices):
        if dev["max_input_channels"] > 0:
            print(f"  [{idx}] {dev['name']} (channels: {dev['max_input_channels']})")
            if keyword.lower() in dev["name"].lower() and matched_idx is None:
                matched_idx = idx

    return matched_idx


def record_audio():
    device_idx = find_camera_device(KEYWORD)

    if device_idx is None:
        print(f"\nCould not auto-detect a device matching '{KEYWORD}'.")
        try:
            device_idx = int(input("Enter the device index number from the list above: "))
        except ValueError:
            print("Invalid index. Exiting.")
            sys.exit(1)

    dev_info = sd.query_devices(device_idx)
    sample_rate = int(dev_info["default_samplerate"])
    channels = min(dev_info["max_input_channels"], 2)  # 1 for mono, 2 for stereo

    print(f"\nRecording {DURATION}s from [{device_idx}] {dev_info['name']} "
          f"({sample_rate} Hz, {channels} ch)...")

    recording = sd.rec(
        int(DURATION * sample_rate),
        samplerate=sample_rate,
        channels=channels,
        device=device_idx,
        dtype="int16",
    )
    sd.wait()  # Wait until recording finishes

    write(OUTPUT_FILE, sample_rate, recording)
    print(f"Done! Saved to '{OUTPUT_FILE}'.")


if name == "main":
    record_audio()