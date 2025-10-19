"""
Advanced Demo of the Enhanced Maths ReACT Agent
"""
from react_agent import MathsReACTAgent
import time

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*60)
    print(f"🔬 {title}")
    print("="*60)

def demo_problem(agent, problem, category=""):
    """Demonstrate a single problem"""
    print(f"\n📝 {category}Problem: {problem}")
    print("-" * 50)
    
    start_time = time.time()
    try:
        answer = agent.solve(problem)
        end_time = time.time()
        print(f"✅ Answer: {answer}")
        print(f"⏱️  Solved in {end_time - start_time:.2f} seconds")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def main():
    """Run comprehensive demo of advanced mathematical capabilities"""
    print("🧮 ADVANCED MATHS REACT AGENT - COMPREHENSIVE DEMO")
    print("="*70)
    print("Showcasing 35+ mathematical tools across multiple domains")
    print("="*70)
    
    # Initialize agent
    try:
        print("\n🤖 Initializing Advanced Agent...")
        agent = MathsReACTAgent()
        print("✅ Agent initialized with advanced mathematical capabilities!")
    except Exception as e:
        print(f"❌ Error initializing agent: {str(e)}")
        return
    
    # Basic Operations Demo
    print_section("BASIC OPERATIONS")
    basic_problems = [
        "What is 123 + 456?",
        "Calculate the square root of 2025",
        "What is 7 factorial?",
        "Calculate 2 to the power of 10"
    ]
    
    for problem in basic_problems:
        demo_problem(agent, problem, "Basic: ")
    
    # Probability & Combinatorics Demo
    print_section("PROBABILITY & COMBINATORICS")
    prob_problems = [
        "Calculate C(10,3) combinations",
        "Find P(8,3) permutations", 
        "What is the probability of getting exactly 3 heads in 5 coin flips with p=0.5?",
        "Calculate the binomial probability for n=20, k=5, p=0.3"
    ]
    
    for problem in prob_problems:
        demo_problem(agent, problem, "Probability: ")
    
    # Statistics Demo
    print_section("STATISTICS")
    stats_problems = [
        "Find the mean of 12, 15, 18, 22, 25, 30",
        "Calculate the standard deviation of 2, 4, 6, 8, 10",
        "What is the z-score of 85 with mean 80 and standard deviation 5?",
        "Calculate the normal distribution PDF at x=1.5 with mean=0 and std=1"
    ]
    
    for problem in stats_problems:
        demo_problem(agent, problem, "Statistics: ")
    
    # Number Theory Demo
    print_section("NUMBER THEORY")
    number_theory_problems = [
        "Is 97 a prime number?",
        "Find the prime factors of 315",
        "Calculate GCD of 48 and 18",
        "Find LCM of 12 and 15",
        "What is the 15th Fibonacci number?",
        "Calculate Euler's totient function φ(12)"
    ]
    
    for problem in number_theory_problems:
        demo_problem(agent, problem, "Number Theory: ")
    
    # Algebra Demo
    print_section("ALGEBRA")
    algebra_problems = [
        "Solve the quadratic equation x² - 5x + 6 = 0",
        "Solve 2x² + 3x - 2 = 0",
        "Find the roots of x² - 4x + 13 = 0"
    ]
    
    for problem in algebra_problems:
        demo_problem(agent, problem, "Algebra: ")
    
    # Geometry Demo
    print_section("GEOMETRY")
    geometry_problems = [
        "Calculate the area of a circle with radius 7",
        "Find the volume of a sphere with radius 4",
        "What is the distance between points (3,4) and (7,1)?",
        "Calculate the volume of a cylinder with radius 3 and height 8",
        "Find the area of a triangle with base 12 and height 8"
    ]
    
    for problem in geometry_problems:
        demo_problem(agent, problem, "Geometry: ")
    
    # Trigonometry Demo
    print_section("TRIGONOMETRY")
    trig_problems = [
        "Find the sine of 30 degrees",
        "Calculate the cosine of π/4 radians",
        "What is the tangent of 45 degrees?"
    ]
    
    for problem in trig_problems:
        demo_problem(agent, problem, "Trigonometry: ")
    
    # Financial Mathematics Demo
    print_section("FINANCIAL MATHEMATICS")
    finance_problems = [
        "Calculate compound interest on $5000 at 6% annual rate for 3 years",
        "What is the present value of $10000 received in 5 years at 4% discount rate?",
        "Calculate monthly payment for a $25000 loan at 5% annual rate for 60 months"
    ]
    
    for problem in finance_problems:
        demo_problem(agent, problem, "Finance: ")
    
    # Advanced Applications Demo
    print_section("ADVANCED APPLICATIONS")
    advanced_problems = [
        "A bag contains 10 red balls and 5 blue balls. What is the probability of drawing exactly 3 red balls in 5 draws without replacement?",
        "Calculate the determinant of the 2x2 matrix [[3,2],[1,4]]",
        "If test scores are normally distributed with mean 75 and standard deviation 10, what is the probability density at score 80?",
        "A company's profit follows the equation P = -2x² + 100x - 800. Find the break-even points."
    ]
    
    for problem in advanced_problems:
        demo_problem(agent, problem, "Advanced: ")
    
    # Summary
    print_section("DEMO COMPLETE")
    print("🎉 Successfully demonstrated advanced mathematical capabilities!")
    print("📊 Categories covered:")
    print("   • Basic Operations (4 tools)")
    print("   • Probability & Combinatorics (3 tools)")
    print("   • Statistics (6 tools)")
    print("   • Number Theory (6 tools)")
    print("   • Algebra (1 tool)")
    print("   • Geometry (5 tools)")
    print("   • Trigonometry (4 tools)")
    print("   • Financial Mathematics (3 tools)")
    print("   • Matrix Operations (1 tool)")
    print("   • Advanced Applications (Complex problem solving)")
    print("\n🚀 Total: 35+ mathematical tools available!")
    print("💡 The agent can handle complex, multi-step mathematical problems")
    print("🔬 Perfect for education, research, and professional applications")

if __name__ == "__main__":
    main()