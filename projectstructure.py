import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(".")

# Define all relative directory and file paths
STRUCTURE = [
    # Root files
    "requirements.txt",
    "env.yml",
    
    # Directories
    "data/",
    
    # Models
    "models/beta_vae.py",
    "models/vq_vae.py",
    "models/pixelcnn.py",
    "models/wgan.py",
    "models/wgan_gp.py",
    
    # Utils
    "utils/dataset.py",
    "utils/metrics.py",
    "utils/fid.py",
    "utils/psnr.py",
    "utils/training_loops.py",
    
    # Notebooks
    "notebooks/partA_vae_vqvae.ipynb",
    "notebooks/partB_wgan.ipynb",
    "notebooks/partC_analysis.ipynb",
    
    # Outputs
    "outputs/vae/",
    "outputs/vqvae/",
    "outputs/wgan/",
    "outputs/wgangp/",
    
    # Report
    "report/partC_report.md",
]

# Minimal valid JSON content so Jupyter notebooks open cleanly without corruption errors
EMPTY_NOTEBOOK_CONTENT = """{
 "cells": [],
 "metadata": {},
 "nbformat": 4,
 "nbformat_minor": 2
}"""


def create_project_structure(root: Path, items: list[str]) -> None:
    """Creates the defined directory and file structure."""
    for item in items:
        path = root / item

        if item.endswith("/"):
            # Create directory
            path.mkdir(parents=True, exist_ok=True)
        else:
            # Create parent directories if they don't exist
            path.parent.mkdir(parents=True, exist_ok=True)

            # Create file if it doesn't already exist
            if not path.exists():
                if path.suffix == ".ipynb":
                    path.write_text(EMPTY_NOTEBOOK_CONTENT)
                else:
                    path.touch()

    print(f"Successfully generated project structure at: {root.resolve()}")


if __name__ == "__main__":
    create_project_structure(PROJECT_ROOT, STRUCTURE)