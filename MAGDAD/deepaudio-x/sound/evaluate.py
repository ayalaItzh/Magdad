from deepaudiox import AudioClassifier, Evaluator

from deepaudiox import audio_classification_dataset_from_dir
from deepaudiox import get_class_mapping_from_dir

# Define a class mapping
class_mapping = get_class_mapping_from_dir(root_dir="../data")

# train_dataset = audio_classification_dataset_from_dir(
#     root_dir="../data",
#     sample_rate=16_000,  # sampling rate in Hz
#     class_mapping=class_mapping
# )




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

# Create dataset with 2-second audio segments
test_dataset = audio_classification_dataset_from_dir(
    root_dir="../test",
    sample_rate=16_000,
    segment_duration=2.0,  # Duration in seconds
    class_mapping=class_mapping
)

from torch.utils.data import DataLoader

dataloader_train = DataLoader(train_dataset, batch_size=32)

for batch in dataloader_train:
    paths = batch["path"]           # File paths
    class_ids = batch["y_true"]     # Shape: (batch_size,)
    class_names = batch["class_name"]  # Class names
    segment_indices = batch["segment_idx"]  # Segment indices
    waveforms = batch["feature"]    # Shape: (batch_size, num_samples)


dataloader_test = DataLoader(test_dataset, batch_size=32)

for batch in dataloader_test:
    paths = batch["path"]           # File paths
    class_ids = batch["y_true"]     # Shape: (batch_size,)
    class_names = batch["class_name"]  # Class names
    segment_indices = batch["segment_idx"]  # Segment indices
    waveforms = batch["feature"]    # Shape: (batch_size, num_samples)




# Load model with architecture and weights restored from checkpoint
classifier = AudioClassifier.from_checkpoint("checkpoint.pt")



# Initialize evaluator
evaluator = Evaluator(
    test_dset=test_dataset,
    model=classifier,
    class_mapping=class_mapping,
    batch_size=32,
    num_workers=4,
    device="cpu",  # "cuda", "mps" (Apple Silicon), or "cpu"
)


# Run evaluation
evaluator.evaluate()

# Access evaluation results
y_true = evaluator.state.y_true       # True labels
y_pred = evaluator.state.y_pred       # Predicted labels
posteriors = evaluator.state.posteriors  # Prediction probabilities