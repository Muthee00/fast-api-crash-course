from huggingface_hub import hf_hub_download
import joblib
model = joblib.load(
	hf_hub_download("SIH/penguin-classifier-sklearn", "sklearn_model.joblib")
)