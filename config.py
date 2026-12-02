
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Output directories
OUTPUT_DIR = BASE_DIR / "outputs"
LOG_DIR = BASE_DIR / "logs"

# Create folders automatically
OUTPUT_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

# Agent configuration
MAX_STEPS = 8
MAX_RETRIES = 2
SEARCH_RESULTS_LIMIT = 5
MAX_WEBPAGE_CHARACTERS = 10000

# Project details
PROJECT_NAME = "Autonomous Research Agent"

print(f"{PROJECT_NAME} configuration loaded.")
