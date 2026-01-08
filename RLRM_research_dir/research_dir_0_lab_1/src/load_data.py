from datasets import load_dataset
import numpy as np

# Load MBPP dataset from HuggingFace
# MBPP (Mostly Basic Python Problems) is a reasoning dataset suitable for the experiment.
dataset = load_dataset("mbpp")

# Prepare MBPP data
train_data = dataset["train"]
total_size = len(train_data)
train_size = int(total_size * 0.9)

train_text = train_data["text"][:train_size]
train_code = train_data["code"][:train_size]
val_text = train_data["text"][train_size:]
val_code = train_data["code"][train_size:]

# Generate Synthetic Sudoku Data locally
# Simulating 9x9 grids flattened to 81 tokens (1-9 digits, 0 for masked)
np.random.seed(42)
num_sudoku = 1000
grid_size = 81
mask_token = 0

# Simulate solutions
sudoku_solutions = np.random.randint(1, 10, size=(num_sudoku, grid_size))
# Create inputs by masking 50% of cells
mask = np.random.rand(num_sudoku, grid_size) < 0.5
sudoku_inputs = np.where(mask, mask_token, sudoku_solutions)

# Split Sudoku data
train_sudoku_idx = int(num_sudoku * 0.9)
train_sudoku_puzzles = sudoku_inputs[:train_sudoku_idx]
train_sudoku_solutions = sudoku_solutions[:train_sudoku_idx]
val_sudoku_puzzles = sudoku_inputs[train_sudoku_idx:]
val_sudoku_solutions = sudoku_solutions[train_sudoku_idx:]

# Print verification
print(f"MBPP Dataset Loaded: {total_size} samples")
print(f"Train/Val Split: {len(train_text)} / {len(val_text)}")
print(f"Sudoku Data Generated: {num_sudoku} samples")
print(f"Train/Val Split: {len(train_sudoku_puzzles)} / {len(val_sudoku_puzzles)}")
print(f"Sample Sudoku Input: {train_sudoku_puzzles[0][:20]}")