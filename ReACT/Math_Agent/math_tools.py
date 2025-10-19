"""
Optimized Advanced Mathematical tools for the ReACT Agent
Enhanced for speed, accuracy, and performance
"""
import math
import statistics
from typing import Union, List, Tuple
from fractions import Fraction
import itertools
import random
import functools
from decimal import Decimal, getcontext

# Set high precision for financial calculations
getcontext().prec = 28

class OptimizedMathTools:
    """Optimized collection of mathematical operation tools"""
    
    def __init__(self):
        # Cache for expensive operations
        self._prime_cache = {}
        self._fibonacci_cache = {0: 0, 1: 1}
        self._factorial_cache = {0: 1, 1: 1}
    """Collection of mathematical operation tools"""
    
    # ==================== OPTIMIZED BASIC OPERATIONS ====================
    
    @staticmethod
    def addition(a: float, b: float) -> float:
        """Optimized addition"""
        return a + b
    
    @staticmethod
    def subtraction(a: float, b: float) -> float:
        """Optimized subtraction"""
        return a - b
    
    @staticmethod
    def multiplication(a: float, b: float) -> float:
        """Optimized multiplication"""
        return a * b
    
    @staticmethod
    def division(a: float, b: float) -> float:
        """Divide a by b"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    @staticmethod
    def square(a: float) -> float:
        """Calculate square of a number"""
        return a ** 2
    
    @staticmethod
    def square_root(a: float) -> float:
        """Calculate square root of a number"""
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(a)
    
    @staticmethod
    def power(base: float, exponent: float) -> float:
        """Calculate base raised to the power of exponent"""
        return base ** exponent
    
    def factorial(self, n: int) -> int:
        """Optimized factorial with caching"""
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        
        if n in self._factorial_cache:
            return self._factorial_cache[n]
        
        # Build up factorial cache iteratively
        start = max(k for k in self._factorial_cache.keys() if k <= n)
        result = self._factorial_cache[start]
        
        for i in range(start + 1, n + 1):
            result *= i
            self._factorial_cache[i] = result
        
        return result
    
    @staticmethod
    def absolute(a: float) -> float:
        """Calculate absolute value of a number"""
        return abs(a)
    
    @staticmethod
    def logarithm(a: float, base: float = math.e) -> float:
        """Calculate logarithm of a number with given base (default: natural log)"""
        if a <= 0:
            raise ValueError("Logarithm is not defined for non-positive numbers")
        if base <= 0 or base == 1:
            raise ValueError("Base must be positive and not equal to 1")
        return math.log(a, base)
    
    @staticmethod
    def sine(angle: float) -> float:
        """Calculate sine of angle in radians"""
        return math.sin(angle)
    
    @staticmethod
    def cosine(angle: float) -> float:
        """Calculate cosine of angle in radians"""
        return math.cos(angle)
    
    @staticmethod
    def tangent(angle: float) -> float:
        """Calculate tangent of angle in radians"""
        return math.tan(angle)
    
    @staticmethod
    def degrees_to_radians(degrees: float) -> float:
        """Convert degrees to radians"""
        return math.radians(degrees)
    
    @staticmethod
    def radians_to_degrees(radians: float) -> float:
        """Convert radians to degrees"""
        return math.degrees(radians)
    
    # ==================== ADVANCED MATHEMATICAL OPERATIONS ====================
    
    @staticmethod
    def combination(n: int, r: int) -> int:
        """Calculate nCr (combinations)"""
        if n < 0 or r < 0 or r > n:
            raise ValueError("Invalid values for combination")
        return math.comb(n, r)
    
    @staticmethod
    def permutation(n: int, r: int) -> int:
        """Calculate nPr (permutations)"""
        if n < 0 or r < 0 or r > n:
            raise ValueError("Invalid values for permutation")
        return math.perm(n, r)
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Calculate Greatest Common Divisor"""
        return math.gcd(abs(a), abs(b))
    
    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Calculate Least Common Multiple"""
        return abs(a * b) // math.gcd(abs(a), abs(b))
    
    def is_prime(self, n: int) -> bool:
        """Optimized prime checking with caching"""
        if n in self._prime_cache:
            return self._prime_cache[n]
        
        if n < 2:
            result = False
        elif n == 2:
            result = True
        elif n % 2 == 0:
            result = False
        else:
            # Optimized trial division
            result = True
            sqrt_n = int(math.sqrt(n)) + 1
            for i in range(3, sqrt_n, 2):
                if n % i == 0:
                    result = False
                    break
        
        # Cache result for future use
        self._prime_cache[n] = result
        return result
    
    @staticmethod
    def prime_factors(n: int) -> List[int]:
        """Find prime factors of a number"""
        if n <= 1:
            return []
        factors = []
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        if n > 1:
            factors.append(n)
        return factors
    
    def fibonacci(self, n: int) -> int:
        """Optimized Fibonacci with memoization"""
        if n < 0:
            raise ValueError("Fibonacci is not defined for negative numbers")
        
        if n in self._fibonacci_cache:
            return self._fibonacci_cache[n]
        
        # Use matrix exponentiation for large n (faster than iteration)
        if n > 50:
            result = self._fibonacci_matrix_power(n)
        else:
            # Use iteration for smaller n
            if n <= 1:
                result = n
            else:
                a, b = 0, 1
                for i in range(2, n + 1):
                    if i not in self._fibonacci_cache:
                        a, b = b, a + b
                        self._fibonacci_cache[i] = b
                    else:
                        a, b = self._fibonacci_cache[i-1], self._fibonacci_cache[i]
                result = b
        
        self._fibonacci_cache[n] = result
        return result
    
    def _fibonacci_matrix_power(self, n: int) -> int:
        """Fast Fibonacci using matrix exponentiation"""
        if n == 0:
            return 0
        
        def matrix_multiply(A, B):
            return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                    [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]
        
        def matrix_power(matrix, power):
            if power == 1:
                return matrix
            if power % 2 == 0:
                half_power = matrix_power(matrix, power // 2)
                return matrix_multiply(half_power, half_power)
            else:
                return matrix_multiply(matrix, matrix_power(matrix, power - 1))
        
        base_matrix = [[1, 1], [1, 0]]
        result_matrix = matrix_power(base_matrix, n)
        return result_matrix[0][1]
    
    @staticmethod
    def quadratic_formula(a: float, b: float, c: float) -> Tuple[complex, complex]:
        """Solve quadratic equation ax² + bx + c = 0"""
        if a == 0:
            raise ValueError("Coefficient 'a' cannot be zero for quadratic equation")
        discriminant = b**2 - 4*a*c
        sqrt_discriminant = math.sqrt(abs(discriminant))
        
        if discriminant >= 0:
            x1 = (-b + sqrt_discriminant) / (2*a)
            x2 = (-b - sqrt_discriminant) / (2*a)
            return (complex(x1, 0), complex(x2, 0))
        else:
            real_part = -b / (2*a)
            imag_part = sqrt_discriminant / (2*a)
            return (complex(real_part, imag_part), complex(real_part, -imag_part))
    
    # ==================== STATISTICS AND PROBABILITY ====================
    
    @staticmethod
    def mean(data: List[float]) -> float:
        """Calculate arithmetic mean"""
        if not data:
            raise ValueError("Cannot calculate mean of empty list")
        return statistics.mean(data)
    
    @staticmethod
    def median(data: List[float]) -> float:
        """Calculate median"""
        if not data:
            raise ValueError("Cannot calculate median of empty list")
        return statistics.median(data)
    
    @staticmethod
    def mode(data: List[float]) -> float:
        """Calculate mode"""
        if not data:
            raise ValueError("Cannot calculate mode of empty list")
        return statistics.mode(data)
    
    @staticmethod
    def standard_deviation(data: List[float]) -> float:
        """Calculate standard deviation"""
        if len(data) < 2:
            raise ValueError("Need at least 2 data points for standard deviation")
        return statistics.stdev(data)
    
    @staticmethod
    def variance(data: List[float]) -> float:
        """Calculate variance"""
        if len(data) < 2:
            raise ValueError("Need at least 2 data points for variance")
        return statistics.variance(data)
    
    @staticmethod
    def correlation_coefficient(x: List[float], y: List[float]) -> float:
        """Calculate Pearson correlation coefficient"""
        if len(x) != len(y) or len(x) < 2:
            raise ValueError("Lists must have same length and at least 2 elements")
        
        n = len(x)
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x[i] * y[i] for i in range(n))
        sum_x2 = sum(xi**2 for xi in x)
        sum_y2 = sum(yi**2 for yi in y)
        
        numerator = n * sum_xy - sum_x * sum_y
        denominator = math.sqrt((n * sum_x2 - sum_x**2) * (n * sum_y2 - sum_y**2))
        
        if denominator == 0:
            raise ValueError("Cannot calculate correlation - zero variance")
        
        return numerator / denominator
    
    @staticmethod
    def binomial_probability(n: int, k: int, p: float) -> float:
        """Calculate binomial probability P(X = k)"""
        if not (0 <= p <= 1):
            raise ValueError("Probability p must be between 0 and 1")
        if not (0 <= k <= n):
            raise ValueError("k must be between 0 and n")
        
        return math.comb(n, k) * (p**k) * ((1-p)**(n-k))
    
    @staticmethod
    def normal_distribution_pdf(x: float, mu: float = 0, sigma: float = 1) -> float:
        """Calculate normal distribution probability density function"""
        if sigma <= 0:
            raise ValueError("Standard deviation must be positive")
        
        coefficient = 1 / (sigma * math.sqrt(2 * math.pi))
        exponent = -0.5 * ((x - mu) / sigma)**2
        return coefficient * math.exp(exponent)
    
    @staticmethod
    def z_score(x: float, mu: float, sigma: float) -> float:
        """Calculate z-score (standard score)"""
        if sigma <= 0:
            raise ValueError("Standard deviation must be positive")
        return (x - mu) / sigma
    
    # ==================== CALCULUS APPROXIMATIONS ====================
    
    @staticmethod
    def derivative_approximation(func_values: List[float], h: float = 1.0) -> List[float]:
        """Approximate derivative using finite differences"""
        if len(func_values) < 2:
            raise ValueError("Need at least 2 function values")
        
        derivatives = []
        for i in range(len(func_values) - 1):
            derivative = (func_values[i + 1] - func_values[i]) / h
            derivatives.append(derivative)
        
        return derivatives
    
    @staticmethod
    def trapezoidal_integration(func_values: List[float], h: float = 1.0) -> float:
        """Approximate definite integral using trapezoidal rule"""
        if len(func_values) < 2:
            raise ValueError("Need at least 2 function values")
        
        integral = 0.5 * (func_values[0] + func_values[-1])
        integral += sum(func_values[1:-1])
        return integral * h
    
    # ==================== GEOMETRY ====================
    
    @staticmethod
    def distance_2d(x1: float, y1: float, x2: float, y2: float) -> float:
        """Calculate distance between two 2D points"""
        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    @staticmethod
    def circle_area(radius: float) -> float:
        """Calculate area of a circle"""
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return math.pi * radius**2
    
    @staticmethod
    def circle_circumference(radius: float) -> float:
        """Calculate circumference of a circle"""
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return 2 * math.pi * radius
    
    @staticmethod
    def triangle_area(base: float, height: float) -> float:
        """Calculate area of a triangle"""
        if base < 0 or height < 0:
            raise ValueError("Base and height cannot be negative")
        return 0.5 * base * height
    
    @staticmethod
    def sphere_volume(radius: float) -> float:
        """Calculate volume of a sphere"""
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return (4/3) * math.pi * radius**3
    
    @staticmethod
    def cylinder_volume(radius: float, height: float) -> float:
        """Calculate volume of a cylinder"""
        if radius < 0 or height < 0:
            raise ValueError("Radius and height cannot be negative")
        return math.pi * radius**2 * height
    
    # ==================== NUMBER THEORY ====================
    
    @staticmethod
    def modular_exponentiation(base: int, exponent: int, modulus: int) -> int:
        """Calculate (base^exponent) mod modulus efficiently"""
        if modulus <= 0:
            raise ValueError("Modulus must be positive")
        return pow(base, exponent, modulus)
    
    @staticmethod
    def euler_totient(n: int) -> int:
        """Calculate Euler's totient function φ(n)"""
        if n <= 0:
            raise ValueError("n must be positive")
        
        result = n
        p = 2
        while p * p <= n:
            if n % p == 0:
                while n % p == 0:
                    n //= p
                result -= result // p
            p += 1
        
        if n > 1:
            result -= result // n
        
        return result
    
    # ==================== MATRIX OPERATIONS ====================
    
    @staticmethod
    def matrix_multiply(A: List[List[float]], B: List[List[float]]) -> List[List[float]]:
        """Multiply two matrices"""
        if not A or not B or len(A[0]) != len(B):
            raise ValueError("Invalid matrix dimensions for multiplication")
        
        rows_A, cols_A = len(A), len(A[0])
        rows_B, cols_B = len(B), len(B[0])
        
        result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]
        
        for i in range(rows_A):
            for j in range(cols_B):
                for k in range(cols_A):
                    result[i][j] += A[i][k] * B[k][j]
        
        return result
    
    @staticmethod
    def matrix_determinant_2x2(matrix: List[List[float]]) -> float:
        """Calculate determinant of a 2x2 matrix"""
        if len(matrix) != 2 or len(matrix[0]) != 2 or len(matrix[1]) != 2:
            raise ValueError("Matrix must be 2x2")
        
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    
    # ==================== FINANCIAL MATHEMATICS ====================
    
    @staticmethod
    def compound_interest(principal: float, rate: float, time: float, n: int = 1) -> float:
        """Optimized compound interest with high precision"""
        if principal < 0 or rate < 0 or time < 0 or n <= 0:
            raise ValueError("Invalid parameters for compound interest")
        
        # Use Decimal for financial precision
        p = Decimal(str(principal))
        r = Decimal(str(rate))
        t = Decimal(str(time))
        n_dec = Decimal(str(n))
        
        result = p * (1 + r/n_dec)**(n_dec * t)
        return float(result)
    
    @staticmethod
    def present_value(future_value: float, rate: float, time: float) -> float:
        """Calculate present value"""
        if future_value < 0 or rate < 0 or time < 0:
            raise ValueError("Invalid parameters for present value")
        
        return future_value / (1 + rate)**time
    
    @staticmethod
    def loan_payment(principal: float, rate: float, periods: int) -> float:
        """Calculate loan payment using amortization formula"""
        if principal <= 0 or rate < 0 or periods <= 0:
            raise ValueError("Invalid parameters for loan payment")
        
        if rate == 0:
            return principal / periods
        
        monthly_rate = rate / 12
        return principal * (monthly_rate * (1 + monthly_rate)**periods) / ((1 + monthly_rate)**periods - 1)
# Backward compatibility - keep the old class name as an alias
MathTools = OptimizedMathTools