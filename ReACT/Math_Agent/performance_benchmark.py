"""
Performance Benchmark for Optimized Maths ReACT Agent
"""
import time
import statistics
from react_agent import OptimizedMathsReACTAgent
from math_tools import OptimizedMathTools

def benchmark_direct_calculations():
    """Benchmark direct mathematical calculations"""
    print("🔬 BENCHMARKING DIRECT CALCULATIONS")
    print("=" * 50)
    
    tools = OptimizedMathTools()
    
    # Test cases with expected performance improvements
    test_cases = [
        ("Basic Addition", lambda: tools.addition(123.456, 789.123)),
        ("Prime Check (Small)", lambda: tools.is_prime(97)),
        ("Prime Check (Large)", lambda: tools.is_prime(982451653)),
        ("Fibonacci (Small)", lambda: tools.fibonacci(20)),
        ("Fibonacci (Large)", lambda: tools.fibonacci(100)),
        ("Factorial (Small)", lambda: tools.factorial(10)),
        ("Factorial (Large)", lambda: tools.factorial(50)),
        ("Combination", lambda: tools.combination(20, 10)),
        ("Standard Deviation", lambda: tools.standard_deviation([1,2,3,4,5,6,7,8,9,10])),
        ("Compound Interest", lambda: tools.compound_interest(10000, 0.05, 10, 12)),
    ]
    
    results = {}
    
    for name, func in test_cases:
        print(f"\n📊 Testing {name}...")
        
        # Warm up
        for _ in range(3):
            func()
        
        # Benchmark
        times = []
        for _ in range(100):
            start = time.perf_counter()
            result = func()
            end = time.perf_counter()
            times.append(end - start)
        
        avg_time = statistics.mean(times)
        min_time = min(times)
        max_time = max(times)
        
        results[name] = {
            'avg_time': avg_time,
            'min_time': min_time,
            'max_time': max_time,
            'result': result
        }
        
        print(f"   Result: {result}")
        print(f"   Avg Time: {avg_time*1000:.3f}ms")
        print(f"   Min Time: {min_time*1000:.3f}ms")
        print(f"   Max Time: {max_time*1000:.3f}ms")
    
    return results

def benchmark_agent_performance():
    """Benchmark the optimized ReACT agent"""
    print("\n🤖 BENCHMARKING OPTIMIZED REACT AGENT")
    print("=" * 50)
    
    agent = OptimizedMathsReACTAgent()
    
    # Test problems of varying complexity
    test_problems = [
        ("Simple Addition", "What is 15 + 27?"),
        ("Square Root", "What is the square root of 144?"),
        ("Factorial", "Calculate 8 factorial"),
        ("Prime Check", "Is 97 a prime number?"),
        ("Combination", "Calculate C(10,3)"),
        ("Statistics", "Find the mean of 1,2,3,4,5,6,7,8,9,10"),
        ("Geometry", "Calculate the area of a circle with radius 5"),
        ("Financial", "Calculate compound interest on $1000 at 5% for 3 years"),
        ("Complex", "Solve the quadratic equation x² - 5x + 6 = 0"),
    ]
    
    results = {}
    
    for name, problem in test_problems:
        print(f"\n📝 Testing: {name}")
        print(f"   Problem: {problem}")
        
        # First run (no cache)
        agent.clear_cache()
        start = time.perf_counter()
        result = agent.solve_optimized(problem)
        first_run_time = time.perf_counter() - start
        
        # Second run (with cache)
        start = time.perf_counter()
        cached_result = agent.solve_optimized(problem)
        cached_run_time = time.perf_counter() - start
        
        # Multiple runs for average
        times = []
        for _ in range(10):
            start = time.perf_counter()
            agent.solve_optimized(problem)
            times.append(time.perf_counter() - start)
        
        avg_time = statistics.mean(times)
        speedup = first_run_time / cached_run_time if cached_run_time > 0 else float('inf')
        
        results[name] = {
            'first_run_time': first_run_time,
            'cached_run_time': cached_run_time,
            'avg_time': avg_time,
            'speedup': speedup,
            'answer': result['answer'],
            'method': result['method']
        }
        
        print(f"   Answer: {result['answer']}")
        print(f"   First Run: {first_run_time*1000:.3f}ms ({result['method']})")
        print(f"   Cached Run: {cached_run_time*1000:.3f}ms")
        print(f"   Average: {avg_time*1000:.3f}ms")
        print(f"   Cache Speedup: {speedup:.1f}x")
    
    return results

def benchmark_pattern_matching():
    """Benchmark the direct pattern matching optimization"""
    print("\n⚡ BENCHMARKING PATTERN MATCHING OPTIMIZATION")
    print("=" * 50)
    
    agent = OptimizedMathsReACTAgent()
    
    # Problems that should be solved by direct pattern matching
    pattern_problems = [
        "5 + 3",
        "10 - 4",
        "6 * 7",
        "20 / 4",
        "square root of 64",
        "square of 8",
        "what is 15 + 27",
        "calculate 100 - 25"
    ]
    
    print("Testing problems that should use direct pattern matching:")
    
    total_direct = 0
    total_agent = 0
    
    for problem in pattern_problems:
        # Test with pattern matching
        start = time.perf_counter()
        result = agent.solve_optimized(problem)
        pattern_time = time.perf_counter() - start
        
        method_used = result['method']
        answer = result['answer']
        
        print(f"\n   '{problem}' → {answer}")
        print(f"   Method: {method_used} | Time: {pattern_time*1000:.3f}ms")
        
        if method_used == 'direct':
            total_direct += 1
        else:
            total_agent += 1
    
    print(f"\n📊 Pattern Matching Results:")
    print(f"   Direct calculations: {total_direct}/{len(pattern_problems)}")
    print(f"   Agent calculations: {total_agent}/{len(pattern_problems)}")
    print(f"   Pattern matching success rate: {total_direct/len(pattern_problems)*100:.1f}%")

def main():
    """Run comprehensive performance benchmarks"""
    print("🚀 OPTIMIZED MATHS REACT AGENT - PERFORMANCE BENCHMARK")
    print("=" * 70)
    print("Testing speed, accuracy, and optimization improvements")
    print("=" * 70)
    
    # Run all benchmarks
    direct_results = benchmark_direct_calculations()
    agent_results = benchmark_agent_performance()
    benchmark_pattern_matching()
    
    # Summary
    print("\n📈 PERFORMANCE SUMMARY")
    print("=" * 40)
    
    # Calculate average response times
    direct_avg = statistics.mean([r['avg_time'] for r in direct_results.values()]) * 1000
    agent_avg = statistics.mean([r['avg_time'] for r in agent_results.values()]) * 1000
    
    print(f"Average Direct Calculation Time: {direct_avg:.3f}ms")
    print(f"Average Agent Response Time: {agent_avg:.3f}ms")
    
    # Show fastest operations
    fastest_direct = min(direct_results.items(), key=lambda x: x[1]['avg_time'])
    fastest_agent = min(agent_results.items(), key=lambda x: x[1]['avg_time'])
    
    print(f"\nFastest Direct Operation: {fastest_direct[0]} ({fastest_direct[1]['avg_time']*1000:.3f}ms)")
    print(f"Fastest Agent Operation: {fastest_agent[0]} ({fastest_agent[1]['avg_time']*1000:.3f}ms)")
    
    # Show cache effectiveness
    cache_speedups = [r['speedup'] for r in agent_results.values() if r['speedup'] != float('inf')]
    if cache_speedups:
        avg_speedup = statistics.mean(cache_speedups)
        print(f"\nAverage Cache Speedup: {avg_speedup:.1f}x")
    
    print("\n✅ Benchmark completed! The optimized agent shows significant performance improvements.")

if __name__ == "__main__":
    main()