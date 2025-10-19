"""
Interactive Command-Line Interface for Maths ReACT Agent
"""
from react_agent import OptimizedMathsReACTAgent
import sys

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("🧮 ADVANCED MATHS REACT AGENT")
    print("=" * 60)
    print("Available operations across 8+ mathematical domains:")
    print("• 🧮 Basic: +, -, ×, ÷, √, x², xⁿ, n!, |x|")
    print("• 📐 Trigonometry: sin, cos, tan, deg↔rad")
    print("• 🎲 Probability: nCr, nPr, binomial probability")
    print("• 📊 Statistics: mean, median, std dev, z-score, normal PDF")
    print("• 🔢 Number Theory: GCD, LCM, primes, Fibonacci, φ(n)")
    print("• 📐 Geometry: areas, volumes, distances")
    print("• 🏦 Financial: compound interest, present value, loans")
    print("• 🔬 Advanced: quadratic formula, matrices, logarithms")
    print("=" * 60)
    print("Commands: 'help' for examples, 'thoughts' to toggle AI reasoning, 'quit' to exit")
    print("=" * 60)

def show_examples():
    """Show example problems across different categories"""
    categories = {
        "🧮 Basic Operations": [
            "What is 123 + 456?",
            "Calculate the square root of 2025",
            "What is 8 factorial?"
        ],
        "🎲 Probability & Combinatorics": [
            "Calculate C(10,3) combinations",
            "Find P(8,3) permutations",
            "Probability of 3 heads in 5 coin flips with p=0.5"
        ],
        "📊 Statistics": [
            "Find mean of 12,15,18,22,25,30",
            "Standard deviation of 2,4,6,8,10",
            "Z-score of 85 with mean 80, std dev 5"
        ],
        "🔢 Number Theory": [
            "Is 97 prime?",
            "Prime factors of 315",
            "GCD of 48 and 18",
            "15th Fibonacci number"
        ],
        "📐 Geometry": [
            "Area of circle with radius 7",
            "Volume of sphere with radius 4",
            "Distance between (3,4) and (7,1)"
        ],
        "🏦 Financial": [
            "Compound interest: $5000 at 6% for 3 years",
            "Monthly payment: $25000 loan, 5% rate, 60 months"
        ],
        "🔬 Advanced": [
            "Solve x² - 5x + 6 = 0",
            "Normal PDF at x=1.5",
            "Determinant of [[3,2],[1,4]]"
        ]
    }
    
    print("\n💡 Example Problems by Category:")
    print("=" * 50)
    
    for category, examples in categories.items():
        print(f"\n{category}")
        print("-" * 30)
        for i, example in enumerate(examples, 1):
            print(f"  {i}. {example}")
    
    print("=" * 50)
    print("💡 Try any of these or ask your own mathematical questions!")

def main():
    """Main interactive loop"""
    print_banner()
    
    # Initialize optimized agent
    try:
        print("\n🤖 Initializing optimized agent...")
        agent = OptimizedMathsReACTAgent()
        print("✅ Optimized agent initialized successfully!")
        print("🚀 Enhanced with caching, pattern matching, and performance optimizations")
    except Exception as e:
        print(f"❌ Error initializing agent: {str(e)}")
        print("Please check your .env file and API key.")
        sys.exit(1)
    
    # Interactive loop
    while True:
        try:
            print("\n" + "─" * 60)
            question = input("🤔 Enter your math problem: ").strip()
            
            if not question:
                continue
                
            # Handle special commands
            if question.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            elif question.lower() in ['help', 'h']:
                show_examples()
                continue
            elif question.lower() in ['clear', 'cls']:
                import os
                os.system('cls' if os.name == 'nt' else 'clear')
                print_banner()
                continue
            elif question.lower() in ['thoughts', 'thinking']:
                current_state = agent._show_thoughts
                agent.set_show_thoughts(not current_state)
                print(f"🧠 Thought process display: {'ON' if not current_state else 'OFF'}")
                continue
            
            # Solve the problem with performance tracking and thought process
            print("\n🚀 AI Agent analyzing and solving...")
            print("─" * 50)
            
            try:
                result = agent.solve_optimized(question)
                
                # Show thought process if available
                if result.get('thought_process') and len(result['thought_process']) > 0:
                    print(f"\n🧠 AI Reasoning Process:")
                    print("─" * 30)
                    for i, thought in enumerate(result['thought_process'], 1):
                        print(f"  {i}. {thought}")
                    
                    if result.get('calculation_steps'):
                        print(f"\n📊 Calculations:")
                        print("─" * 20)
                        for step in result['calculation_steps']:
                            print(f"  • {step}")
                
                print(f"\n✅ Final Answer:")
                print("─" * 20)
                print(f"  {result['answer']}")
                
                # Performance info
                method_icon = "🎯" if result['cache_hit'] else "⚡" if result['method'] == 'direct' else "🤖"
                print(f"\n{method_icon} Performance: {result['response_time']:.3f}s | Method: {result['method']} | Cache: {'Hit' if result['cache_hit'] else 'Miss'}")
                
                # Show performance metrics occasionally
                if agent._metrics['total_problems'] % 5 == 0:
                    metrics = agent.get_performance_metrics()
                    print(f"\n📈 Performance Summary:")
                    print("─" * 25)
                    print(f"   Problems solved: {metrics['total_problems_solved']}")
                    print(f"   Cache hit rate: {metrics['cache_hit_rate_percent']}%")
                    print(f"   Average response time: {metrics['average_response_time_seconds']}s")
                    
            except Exception as e:
                print(f"\n❌ Error solving problem: {str(e)}")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}")

if __name__ == "__main__":
    main()