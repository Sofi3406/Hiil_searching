**🧗 Hill Climbing — Local Search with Neighbor Evaluation**

This project implements the Steepest-Ascent Hill Climbing algorithm, a local search technique used in Artificial Intelligence to solve optimization problems. The algorithm iteratively improves a single solution by evaluating neighboring states and moving toward those with higher objective function values.

The implementation is written in pure Python, following academic guidelines that avoid high-level machine learning libraries, and demonstrates the algorithm’s behavior through detailed convergence output.

 **Project Overview**

Algorithm: Steepest-Ascent Hill Climbing

Search Type: Local Search

Problem Type: Mathematical Function Optimization

Language: Python

Libraries Used: random (standard library only)


** Problem Definition**

The objective is to maximize the following mathematical function:

f(x)=−x2+4x

Problem Characteristics

State: A real-valued variable 
State Space: Continuous and bounded
Goal: Find the value of x that maximizes f(x)
Global Maximum:
     x = 2
     f(2) = 4
⚙️ How Hill Climbing Works

Start from a random initial state

Generate neighboring states using a fixed step size

Evaluate neighbors using the objective function

Move to the neighbor with the highest improvement

Stop when no better neighbor exists (local/global optimum)

This project uses the Steepest-Ascent variant, which evaluates all neighbors before selecting the best move.


** Implementation Details**

State Representation: Single variable x
Initialization: Random value within a predefined range

Neighbor Generation:
         Neighbors(x) = {x + δ, x - δ}
    
    Step Size (δ): 0.1

Stopping Criteria:

No improvement found

Maximum iterations reached

Tracking:

   Initial state

   Each iteration’s state and objective value

    Total iterations

**Sample Output**

  Initial x: -4.1961

 *** Hill Climbing Results ***

 -----------------------------

Final Solution: x = 2.0039
Objective Value: f(x) = 4.0000
Iterations: 63
-----------------------------

Convergence Path:
Step 1: x = -4.1961, f(x) = -34.3919
...
Step 63: x = 2.0039, f(x) = 4.0000


**Interpretation**

The algorithm successfully converges to the global maximum
Small deviations from x = 2 are due to the discrete step size
Iteration count depends on the initial state


**⚠️ Limitations**

Local Optima: May stop at suboptimal solutions in complex functions

Plateaus: Flat regions can halt progress

Initialization Sensitivity: Different starting points yield different paths

No Global Exploration: Cannot escape local maxima without enhancements


**References**

https://rajagopalvenkat.com/teaching/resources/AI/ch4.html

https://techzzers.wordpress.com/hill-climbing-algorithm/

https://cameledge.com/post/ai/local-search-algorithms

https://www.geeksforgeeks.org/artificial-intelligence/introduction-hill-climbing-artificial-intelligence/

https://courses.cs.washington.edu/courses/cse573/12sp/lectures/04-lsearch

**👩‍💻 Author**

Rumeysa Abdela 
Sofiya Yasin
Yasmin Anwar 
4th Year Computer Science Student
