# 1. Import the library
from inference_sdk import InferenceHTTPClient, InferenceConfiguration

# 2. Connect to your workflow
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="z80eNMQ4YIIkvsfgUsQl"
).configure(InferenceConfiguration(
    api_key_transport="header"  # header-based auth (inference v1.5.0+)
))

# 3. Run your workflow on an image
result = client.run_workflow(
    workspace_name="roys-workspace-2g2r7",
    workflow_id="uniform-detection-poc-1-yolov8s-t1-vuniform-detection-poc-1-yolov8s-t1-logic",
    images={
        "image": "image3.jpg", # Path to your image file
    },
    use_cache=True # Speeds up repeated requests
)

# 4. Get your results
print(result)