"""
Execute the box_blur notebook and generate all outputs
"""
import sys
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import time
from pathlib import Path

# Set working directory to script location
os.chdir(Path(__file__).parent)

print("Starting Q2: Image Blurring Implementation and Performance Analysis")
print("=" * 70)

# 1. Generate input image
print("\n1. GENERATING INPUT IMAGE")
print("-" * 70)

def generate_input_image():
    """Generate a 400x200 grayscale image with white text on black background."""
    img = Image.new('L', (400, 200), color=0)
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    text = "SSD TAs ARE THE BEST"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (400 - text_width) // 2
    y = (200 - text_height) // 2
    
    draw.text((x, y), text, fill=255, font=font)
    original_image = np.array(img, dtype=np.uint8)
    
    print(f"Generated image shape: {original_image.shape}")
    print(f"Image dtype: {original_image.dtype}")
    print(f"Pixel value range: [{original_image.min()}, {original_image.max()}]")
    
    return original_image

original_image = generate_input_image()

# 2. Implement blur_python
print("\n2. IMPLEMENTING ITERATIVE PYTHON APPROACH")
print("-" * 70)

def blur_python(image):
    """Apply 3x3 mean blur using nested for loops."""
    height, width = image.shape
    blurred = np.zeros_like(image, dtype=np.float64)
    
    for i in range(1, height - 1):
        for j in range(1, width - 1):
            pixel_sum = 0.0
            for di in range(-1, 2):
                for dj in range(-1, 2):
                    pixel_sum += image[i + di, j + dj]
            blurred[i, j] = pixel_sum / 9.0
    
    blurred = np.clip(blurred, 0, 255).astype(np.uint8)
    return blurred

print("blur_python function defined successfully!")

# 3. Implement blur_numpy
print("\n3. IMPLEMENTING VECTORIZED NUMPY APPROACH")
print("-" * 70)

def blur_numpy(image):
    """Apply 3x3 mean blur using NumPy vectorized operations."""
    height, width = image.shape
    img_float = image.astype(np.float64)
    blurred = np.zeros_like(img_float)
    
    offsets = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),  (0, 0),  (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    
    for di, dj in offsets:
        shifted = img_float[1+di:height-1+di, 1+dj:width-1+dj]
        blurred[1:height-1, 1:width-1] += shifted
    
    blurred[1:height-1, 1:width-1] /= 9.0
    blurred = np.clip(blurred, 0, 255).astype(np.uint8)
    
    return blurred

print("blur_numpy function defined successfully!")

# 4. Benchmark
print("\n4. BENCHMARKING PERFORMANCE")
print("-" * 70)

print("Benchmarking blur_python...")
start_time = time.time()
blurred_python = blur_python(original_image)
python_time = time.time() - start_time
print(f"blur_python execution time: {python_time:.6f} seconds")

print("\nBenchmarking blur_numpy...")
start_time = time.time()
blurred_numpy = blur_numpy(original_image)
numpy_time = time.time() - start_time
print(f"blur_numpy execution time: {numpy_time:.6f} seconds")

# 5. Performance comparison
print("\n" + "=" * 70)
print("PERFORMANCE COMPARISON")
print("=" * 70)
print(f"blur_python time:  {python_time:.6f} seconds")
print(f"blur_numpy time:   {numpy_time:.6f} seconds")
print(f"Speedup factor:    {python_time / numpy_time:.2f}x")
print(f"Performance gain:  {((python_time - numpy_time) / python_time * 100):.1f}%")
print("=" * 70)

# 6. Visualization
print("\n5. GENERATING VISUALIZATION")
print("-" * 70)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(original_image, cmap='gray', vmin=0, vmax=255)
axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
axes[0].axis('off')

axes[1].imshow(blurred_python, cmap='gray', vmin=0, vmax=255)
axes[1].set_title(f'Blurred (Python)\nTime: {python_time:.6f}s', fontsize=14, fontweight='bold')
axes[1].axis('off')

axes[2].imshow(blurred_numpy, cmap='gray', vmin=0, vmax=255)
axes[2].set_title(f'Blurred (NumPy)\nTime: {numpy_time:.6f}s', fontsize=14, fontweight='bold')
axes[2].axis('off')

plt.tight_layout()
plt.savefig('blur_comparison.png', dpi=150, bbox_inches='tight')
print("Visualization saved as 'blur_comparison.png'")

# 7. Verification
print("\n6. VERIFICATION")
print("-" * 70)

difference = np.abs(blurred_python.astype(np.int16) - blurred_numpy.astype(np.int16))
max_difference = np.max(difference)
mean_difference = np.mean(difference)

print(f"Maximum pixel difference: {max_difference}")
print(f"Mean pixel difference:    {mean_difference:.6f}")
print(f"Identical results:        {np.array_equal(blurred_python, blurred_numpy)}")

if max_difference == 0:
    print("\n✓ SUCCESS: Both implementations produce identical results!")
else:
    print(f"\n⚠ WARNING: Outputs differ by up to {max_difference} pixel value(s)")

print("\n" + "=" * 70)
print("ANALYSIS COMPLETE!")
print("=" * 70)
print("\nGenerated Files:")
print("  - blur_comparison.png (visualization)")
print("\nNext Steps:")
print("  - Review blur_comparison.png for visual verification")
print("  - Check box_blur.ipynb for complete analysis and discussion")
print("  - Read README.md for detailed documentation")
print("\n" + "=" * 70)
