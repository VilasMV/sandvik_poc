from vertexai.preview.generative_models import GenerativeModel
import vertexai

PROJECT_ID = "PASTE_CLIENT_PROJECT_ID"
LOCATION = "us-central1"  # most common

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION
)

model = GenerativeModel("gemini-1.5-pro")

response = model.generate_content(
    "Say hello in one sentence."
)

print(response.text)
