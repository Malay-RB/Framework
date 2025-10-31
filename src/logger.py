import os
import logging
from datetime import datetime

# ---------------- CONFIG ----------------
# Set your log level here: "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
LOG_LEVEL = "INFO"
# ----------------------------------------

base_dir = os.path.dirname(__file__)
log_dir = os.path.join(base_dir, "logs")

# Subfolders
pipeline_log_dir = os.path.join(log_dir, "pipeline")
validation_log_dir = os.path.join(log_dir, "validation")

os.makedirs(pipeline_log_dir, exist_ok=True)
os.makedirs(validation_log_dir, exist_ok=True)

timestamp = datetime.now().strftime("%Y_%m_%d_at_%H-%M-%S")

pipeline_log_file = os.path.join(pipeline_log_dir, f"pipeline_{timestamp}.log")
validation_log_file = os.path.join(validation_log_dir, f"validation_{timestamp}.log")

# Convert LOG_LEVEL string to logging constant
level = getattr(logging, LOG_LEVEL.upper(), logging.INFO)

# ---------------- EXACT LEVEL FILTER ----------------
class ExactLevelFilter(logging.Filter):
    def __init__(self, level):
        self.level = level
    def filter(self, record):
        return record.levelno == self.level

# Common formatter
formatter = logging.Formatter(
    "[%(asctime)s] [%(levelname)s] %(message)s",
    "%Y-%m-%d %H:%M:%S"
)

# ---------------- PIPELINE LOGGER ----------------
pipeline_logger = logging.getLogger("pipeline")
pipeline_logger.setLevel(logging.DEBUG)  # capture all, filter decides output
pipeline_logger.propagate = False

if not pipeline_logger.handlers:
    handler = logging.FileHandler(pipeline_log_file, mode="w", encoding="utf-8")
    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)
    handler.addFilter(ExactLevelFilter(level))
    pipeline_logger.addHandler(handler)

# ---------------- VALIDATION LOGGER ----------------
validation_logger = logging.getLogger("validation")
validation_logger.setLevel(logging.DEBUG)
validation_logger.propagate = False

if not validation_logger.handlers:
    handler = logging.FileHandler(validation_log_file, mode="w", encoding="utf-8")
    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)
    handler.addFilter(ExactLevelFilter(level))
    validation_logger.addHandler(handler)

# ---------------- VIDEO LOGGER (shares pipeline log) ----------------
video_logger = logging.getLogger("video")
video_logger.setLevel(logging.DEBUG)
video_logger.propagate = False

if not video_logger.handlers:
    handler = logging.FileHandler(pipeline_log_file, mode="a", encoding="utf-8")
    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)
    handler.addFilter(ExactLevelFilter(level))
    video_logger.addHandler(handler)

# ---------------- TEST (Optional) ----------------
if __name__ == "__main__":
    pipeline_logger.debug("DEBUG message (should not appear if LOG_LEVEL=INFO)")
    pipeline_logger.info("INFO message (should appear if LOG_LEVEL=INFO)")
    pipeline_logger.error("ERROR message (should not appear if LOG_LEVEL=INFO)")
    validation_logger.info("Validation info log")
    video_logger.info("Video generation completed")
