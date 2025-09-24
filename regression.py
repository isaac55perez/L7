import numpy as np
import matplotlib.pyplot as plt
import random

def distance_point_to_line(x, y, a, b):
    """
    Calculate the perpendicular distance from point (x,y) to line y = ax + b
    Formula: |ax - y + b| / sqrt(a^2 + 1)
    """
    return abs(a * x - y + b) / np.sqrt(a**2 + 1)

def calculate_mean_error(points, a, b):
    """
    Calculate mean squared error for all points to the line y = ax + b
    """
    total_error = 0
    n = len(points)
    
    for x, y in points:
        dist = distance_point_to_line(x, y, a, b)
        total_error += dist**2
    
    return total_error / n

# Parameters
n = 1000  # number of vectors (points)
t = 100   # number of lines to test

# Step 1: Generate n random points with coordinates normalized between 0.0 and 1.0
print(f"Generating {n} random points...")
points = []
for i in range(n):
    x = random.uniform(0.0, 1.0)
    y = random.uniform(0.0, 1.0)
    points.append((x, y))

# Initialize variables to track the best line
best_slope = None
best_bias = None
best_error = float('inf')

print(f"\nTesting {t} random lines...")
print("Slope\t\tBias\t\tMean Error")
print("-" * 50)

# Step 2: Test t random lines
for i in range(t):
    # Generate random slope and bias
    # Using reasonable ranges for slope and bias
    a = random.uniform(-5.0, 5.0)  # slope
    b = random.uniform(-2.0, 2.0)  # bias
    
    # Calculate mean error for this line
    mean_error = calculate_mean_error(points, a, b)
    
    # Display current line parameters and error
    print(f"{a:.6f}\t{b:.6f}\t{mean_error:.6f}")
    
    # Check if this is the best line so far
    if mean_error < best_error:
        best_error = mean_error
        best_slope = a
        best_bias = b
        print(f"*** New best line found! ***")

# Step 3: Display the best line and create the plot
print(f"\n" + "="*60)
print("BEST LINE FOUND:")
print(f"Slope (a): {best_slope:.6f}")
print(f"Bias (b): {best_bias:.6f}")
print(f"Mean Error: {best_error:.6f}")
print("="*60)

# Create the plot
plt.figure(figsize=(10, 8))

# Extract x and y coordinates for plotting
x_coords = [point[0] for point in points]
y_coords = [point[1] for point in points]

# Plot all points
plt.scatter(x_coords, y_coords, c='blue', alpha=0.6, s=20, label=f'{n} Random Points')

# Plot the best line
x_line = np.linspace(0, 1, 100)
y_line = best_slope * x_line + best_bias
plt.plot(x_line, y_line, 'red', linewidth=2, 
         label=f'Best Line: y = {best_slope:.3f}x + {best_bias:.3f}')

# Set plot properties
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.xlabel('X')
plt.ylabel('Y')
plt.title(f'Best Fitting Line (Mean Squared Error: {best_error:.6f})')
plt.legend()
plt.grid(True, alpha=0.3)

# Show the plot
plt.tight_layout()
plt.show()

print(f"\nProgram completed. Tested {t} random lines on {n} points.")