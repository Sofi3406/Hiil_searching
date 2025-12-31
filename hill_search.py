import random
# Objective function: f(x) = -x^2 + 4x
def objective_function(x):
    return -x**2 + 4*x

def hill_climbing(step_size=0.1, max_iterations=100, x_min=-10, x_max=10):

    current_x = random.uniform(x_min, x_max)
    current_value = objective_function(current_x)

    path = [(current_x, current_value)]

    iterations = 0

    while iterations < max_iterations:
        iterations += 1

        # Generate neighbors
        neighbors = [current_x + step_size, current_x - step_size]

        best_neighbor = current_x
        best_value = current_value

        # Evaluate neighbors
        for neighbor in neighbors:
            value = objective_function(neighbor)
            if value > best_value:
                best_neighbor = neighbor
                best_value = value

        if best_value <= current_value:
            break

        current_x = best_neighbor
        current_value = best_value

        path.append((current_x, current_value))

    return current_x, current_value, iterations, path

solution_x, solution_value, steps, path = hill_climbing()

print(f"Initial x: {path[0][0]:.4f}")
print("\n *** Hill Climbing Results ***")
print("\n -----------------------------")
print(f"Final Solution: x = {solution_x:.4f}")
print(f"Objective Value: f(x) = {solution_value:.4f}")
print(f"Iterations: {steps}")
print("\n -----------------------------")
print("\nConvergence Path:")
for i, (x, value) in enumerate(path, start=1):
    print(f"Step {i}: x = {x:.4f}, f(x) = {value:.4f}")
