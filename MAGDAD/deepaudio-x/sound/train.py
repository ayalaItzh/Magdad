from deepaudiox import audio_classification_dataset_from_dir
from deepaudiox import get_class_mapping_from_dir

# Define a class mapping
class_mapping = get_class_mapping_from_dir(root_dir="../data")

# train_dataset = audio_classification_dataset_from_dir(
#     root_dir="../data",
#     sample_rate=16_000,  # sampling rate in Hz
#     class_mapping=class_mapping
# )

# Create dataset with 2-second audio segments
train_dataset = audio_classification_dataset_from_dir(
    root_dir="../data",
    sample_rate=16_000,
    segment_duration=2.0,  # Duration in seconds
    class_mapping=class_mapping
)

from torch.utils.data import DataLoader

dataloader = DataLoader(train_dataset, batch_size=32)

for batch in dataloader:
    paths = batch["path"]           # File paths
    class_ids = batch["y_true"]     # Shape: (batch_size,)
    class_names = batch["class_name"]  # Class names
    segment_indices = batch["segment_idx"]  # Segment indices
    waveforms = batch["feature"]    # Shape: (batch_size, num_samples)


from deepaudiox import AudioClassifier

# Initialize classifier with pretrained BEATs backbone
classifier = AudioClassifier(
    num_classes=11,              # Number of output classes
    backbone="beats",            # Pretrained backbone (e.g., "beats")
    sample_rate=16_000,          # Audio sample rate
    pretrained=True,             # Use pretrained weights
    freeze_backbone=True         # Freeze backbone for fine-tuning
)


from deepaudiox import Backbone

backbone = Backbone(
    backbone="beats",
    pretrained=True,
    freeze_backbone=True,
    pooling="gap",
    sample_rate=16_000
)

from deepaudiox import Trainer

# Initialize trainer with defaults
trainer = Trainer(
    train_dset=train_dataset,
    model=classifier,
    validation_dset=train_dataset,  # Optional
    batch_size=32,
    epochs=10,
    num_workers=4,
    patience=20,
    device="cpu",  # "cuda", "mps" (Apple Silicon), or "cpu"
)

# Start training
trainer.train()