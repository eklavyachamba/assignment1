#Name- Eklavya Chauhan, Roll no-2311067
#Ques3
from mylib import LCG
import numpy as np
import matplotlib.pyplot as plt
import math

lcg = LCG()

def pi_estimator(N):
    x_coord = np.array(lcg.generate_floats(N))
    y_coord = np.array(lcg.generate_floats(N))
    
    # Count how many points are inside the quarter circle
    inside_points = np.sum(x_coord**2 + y_coord**2 <= 1)
    # Estimate pi using the ratio of points inside the quarter circle to total points
    
    return 4 * inside_points / N

Num_throws = range(20, 2000)  # 20 < N < 2000 requirement
pi_values = [pi_estimator(N) for N in Num_throws]  # Convert the generated values  to list
print("average of pi values:", np.mean(pi_values))


plt.scatter(Num_throws, pi_values, color="blue", s=10, label="Estimate pi")
plt.axhline(np.pi, color="red", linestyle="--", label="True pi")
plt.xlabel("Number of throws (N)")
plt.ylabel("Estimated pi")
plt.title("pi estimation using throwing method")
plt.legend()
plt.grid(True)
plt.show()

#Ques4

lcg=LCG(seed=1234) # created random seed

def exponential(n):     # define the exponential number generated from LCG
    starter= lcg.generate_floats(n)
    exponentials= np.array([-np.log(s) for s in starter if s>0])
    return exponentials

data=exponential(5000)
print(data)

# Plot histogram
plt.hist(data, bins=30, density=True, alpha=0.7, color='blue')
plt.title("Exponential Distribution")
plt.xlabel("x")
plt.ylabel("Probability Density")
plt.show()



























