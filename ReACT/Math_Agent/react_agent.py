"""
Optimized Advanced Maths ReACT Agent with LangChain
Enhanced for speed, accuracy, and performance
"""
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate as ReactPromptTemplate
from os import getenv
from dotenv import load_dotenv
from math_tools import MathTools
import re
import time
import functools
from typing import Dict, Any, Optional

# Load environment variables
load_dotenv()

class OptimizedMathsReACTAgent:
    def __init__(self):
        # Initialize the LLM with optimized settings
        self.llm = ChatOpenAI(
            api_key=getenv("OPENROUTER_API_KEY"),
            base_url=getenv("OPENROUTER_BASE_URL"),
            model="z-ai/glm-4.5-air:free",
            temperature=0,
            max_tokens=1000,
            request_timeout=30,
        )
        
        # Initialize math tools
        self.math_tools = MathTools()
        
        # Cache for frequently used calculations
        self._calculation_cache = {}
        
        # Performance metrics
        self._metrics = {
            'total_problems': 0,
            'cache_hits': 0,
            'average_response_time': 0.0
        }
        
        # Thought process tracking
        self._show_thoughts = True
        self._last_thought_process = []
        
        # Create optimized tools for the agent
        self.tools = self._create_optimized_tools()
        
        # Create the ReACT agent with optimized settings
        self.agent = self._create_optimized_agent()
    
    def _create_optimized_tools(self):
        """Create optimized mathematical tools with intelligent routing"""
        return [
            # High-frequency basic operations (optimized for speed)
            Tool(name="add", description="Add numbers: a,b → a+b", func=self._fast_addition),
            Tool(name="subtract", description="Subtract: a,b → a-b", func=self._fast_subtraction),
            Tool(name="multiply", description="Multiply: a,b → a×b", func=self._fast_multiplication),
            Tool(name="divide", description="Divide: a,b → a÷b", func=self._fast_division),
            Tool(name="power", description="Power: base,exp → base^exp", func=self._fast_power),
            Tool(name="sqrt", description="Square root: a → √a", func=self._fast_sqrt),
            Tool(name="square", description="Square: a → a²", func=self._fast_square),
            Tool(name="factorial", description="Factorial: n → n!", func=self._factorial_wrapper),
            Tool(name="abs", description="Absolute: a → |a|", func=self._absolute_wrapper),
            Tool(name="log", description="Logarithm: num,base → log_base(num)", func=self._logarithm_wrapper),
            
            # Trigonometry
            Tool(name="sin", description="Sine: angle_rad → sin(angle)", func=self._sine_wrapper),
            Tool(name="cos", description="Cosine: angle_rad → cos(angle)", func=self._cosine_wrapper),
            Tool(name="tan", description="Tangent: angle_rad → tan(angle)", func=self._tangent_wrapper),
            Tool(name="deg2rad", description="Degrees to radians: deg → rad", func=self._degrees_to_radians_wrapper),
            
            # Advanced operations
            Tool(name="combination", description="Combinations: n,r → C(n,r)", func=self._combination_wrapper),
            Tool(name="permutation", description="Permutations: n,r → P(n,r)", func=self._permutation_wrapper),
            Tool(name="gcd", description="Greatest Common Divisor: a,b → gcd(a,b)", func=self._gcd_wrapper),
            Tool(name="prime_check", description="Prime test: n → true/false", func=self._is_prime_wrapper),
            Tool(name="fibonacci", description="Fibonacci: n → F(n)", func=self._fibonacci_wrapper),
            
            # Statistics
            Tool(name="mean", description="Average: num1,num2,... → mean", func=self._mean_wrapper),
            Tool(name="std_dev", description="Standard deviation: num1,num2,... → σ", func=self._standard_deviation_wrapper),
            
            # Geometry
            Tool(name="circle_area", description="Circle area: radius → πr²", func=self._circle_area_wrapper),
            Tool(name="distance_2d", description="2D distance: x1,y1,x2,y2 → distance", func=self._distance_2d_wrapper),
            
            # Advanced
            Tool(name="quadratic", description="Quadratic solver: a,b,c → roots", func=self._quadratic_formula_wrapper),
        ]
    
    # ==================== OPTIMIZED FAST CALCULATIONS ====================
    
    def _fast_addition(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 2:
                a, b = float(parts[0]), float(parts[1])
                return f"{a + b}"
            return "Error: Need exactly 2 numbers"
        except:
            return "Error: Invalid input format"
    
    def _fast_subtraction(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 2:
                a, b = float(parts[0]), float(parts[1])
                return f"{a - b}"
            return "Error: Need exactly 2 numbers"
        except:
            return "Error: Invalid input format"
    
    def _fast_multiplication(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 2:
                a, b = float(parts[0]), float(parts[1])
                return f"{a * b}"
            return "Error: Need exactly 2 numbers"
        except:
            return "Error: Invalid input format"
    
    def _fast_division(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 2:
                a, b = float(parts[0]), float(parts[1])
                if b == 0:
                    return "Error: Division by zero"
                return f"{a / b}"
            return "Error: Need exactly 2 numbers"
        except:
            return "Error: Invalid input format"
    
    def _fast_power(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 2:
                base, exp = float(parts[0]), float(parts[1])
                return f"{base ** exp}"
            return "Error: Need base and exponent"
        except:
            return "Error: Invalid input format"
    
    def _fast_sqrt(self, input_str: str) -> str:
        try:
            a = float(input_str.strip())
            if a < 0:
                return "Error: Cannot take square root of negative number"
            return f"{a ** 0.5}"
        except:
            return "Error: Invalid input format"
    
    def _fast_square(self, input_str: str) -> str:
        try:
            a = float(input_str.strip())
            return f"{a * a}"
        except:
            return "Error: Invalid input format"
    
    # ==================== WRAPPER METHODS ====================
    
    def _factorial_wrapper(self, input_str: str) -> str:
        try:
            n = int(float(input_str.strip()))
            return f"{self.math_tools.factorial(n)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _absolute_wrapper(self, input_str: str) -> str:
        try:
            a = float(input_str.strip())
            return f"{self.math_tools.absolute(a)}"
        except:
            return "Error: Invalid input"
    
    def _logarithm_wrapper(self, input_str: str) -> str:
        try:
            parts = input_str.split(',')
            if len(parts) == 1:
                a = float(parts[0])
                return f"{self.math_tools.logarithm(a)}"
            else:
                a, base = map(float, parts)
                return f"{self.math_tools.logarithm(a, base)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _sine_wrapper(self, input_str: str) -> str:
        try:
            angle = float(input_str.strip())
            return f"{self.math_tools.sine(angle)}"
        except:
            return "Error: Invalid input"
    
    def _cosine_wrapper(self, input_str: str) -> str:
        try:
            angle = float(input_str.strip())
            return f"{self.math_tools.cosine(angle)}"
        except:
            return "Error: Invalid input"
    
    def _tangent_wrapper(self, input_str: str) -> str:
        try:
            angle = float(input_str.strip())
            return f"{self.math_tools.tangent(angle)}"
        except:
            return "Error: Invalid input"
    
    def _degrees_to_radians_wrapper(self, input_str: str) -> str:
        try:
            degrees = float(input_str.strip())
            return f"{self.math_tools.degrees_to_radians(degrees)}"
        except:
            return "Error: Invalid input"
    
    def _combination_wrapper(self, input_str: str) -> str:
        try:
            n, r = map(int, input_str.split(','))
            return f"{self.math_tools.combination(n, r)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _permutation_wrapper(self, input_str: str) -> str:
        try:
            n, r = map(int, input_str.split(','))
            return f"{self.math_tools.permutation(n, r)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _gcd_wrapper(self, input_str: str) -> str:
        try:
            a, b = map(int, input_str.split(','))
            return f"{self.math_tools.gcd(a, b)}"
        except:
            return "Error: Invalid input"
    
    def _is_prime_wrapper(self, input_str: str) -> str:
        try:
            n = int(input_str.strip())
            result = self.math_tools.is_prime(n)
            return f"{n} is {'prime' if result else 'not prime'}"
        except:
            return "Error: Invalid input"
    
    def _fibonacci_wrapper(self, input_str: str) -> str:
        try:
            n = int(input_str.strip())
            return f"{self.math_tools.fibonacci(n)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _mean_wrapper(self, input_str: str) -> str:
        try:
            data = [float(x.strip()) for x in input_str.split(',')]
            return f"{self.math_tools.mean(data)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _standard_deviation_wrapper(self, input_str: str) -> str:
        try:
            data = [float(x.strip()) for x in input_str.split(',')]
            return f"{self.math_tools.standard_deviation(data):.4f}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _circle_area_wrapper(self, input_str: str) -> str:
        try:
            radius = float(input_str.strip())
            return f"{self.math_tools.circle_area(radius):.4f}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _distance_2d_wrapper(self, input_str: str) -> str:
        try:
            x1, y1, x2, y2 = map(float, input_str.split(','))
            return f"{self.math_tools.distance_2d(x1, y1, x2, y2):.4f}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _quadratic_formula_wrapper(self, input_str: str) -> str:
        try:
            a, b, c = map(float, input_str.split(','))
            x1, x2 = self.math_tools.quadratic_formula(a, b, c)
            return f"x₁ = {x1}, x₂ = {x2}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def _create_optimized_agent(self):
        """Create optimized ReACT agent"""
        optimized_prompt = ReactPromptTemplate.from_template("""
You are an expert mathematical calculator. Solve problems quickly and accurately.

Available tools: {tools}
Tool names: {tool_names}

Question: {input}
Thought: {agent_scratchpad}

Format:
Thought: [brief analysis]
Action: [tool_name]
Action Input: [input_format]
Observation: [result]
Final Answer: [numerical result]
""")
        
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=optimized_prompt
        )
        
        return AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=self._show_thoughts,
            handle_parsing_errors=True,
            max_iterations=5,
            return_intermediate_steps=True  # Enable to capture thought process
        )
    
    def _try_direct_calculation(self, question: str) -> Optional[Dict[str, Any]]:
        """Try to solve simple problems directly with thought process"""
        question_lower = question.lower().strip()
        
        # Simple addition
        add_pattern = r'(?:what is |calculate |find )?(\d+(?:\.\d+)?)\s*\+\s*(\d+(?:\.\d+)?)'
        match = re.search(add_pattern, question_lower)
        if match:
            a, b = float(match.group(1)), float(match.group(2))
            result = a + b
            thought = f"This is a simple addition: {a} + {b} = {result}"
            return {
                'answer': f"{result}",
                'thought_process': [thought],
                'calculation_steps': [f"{a} + {b} = {result}"]
            }
        
        # Simple subtraction
        sub_pattern = r'(?:what is |calculate |find )?(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)'
        match = re.search(sub_pattern, question_lower)
        if match:
            a, b = float(match.group(1)), float(match.group(2))
            result = a - b
            thought = f"This is a simple subtraction: {a} - {b} = {result}"
            return {
                'answer': f"{result}",
                'thought_process': [thought],
                'calculation_steps': [f"{a} - {b} = {result}"]
            }
        
        # Simple multiplication
        mult_pattern = r'(?:what is |calculate |find )?(\d+(?:\.\d+)?)\s*[×*]\s*(\d+(?:\.\d+)?)'
        match = re.search(mult_pattern, question_lower)
        if match:
            a, b = float(match.group(1)), float(match.group(2))
            result = a * b
            thought = f"This is a simple multiplication: {a} × {b} = {result}"
            return {
                'answer': f"{result}",
                'thought_process': [thought],
                'calculation_steps': [f"{a} × {b} = {result}"]
            }
        
        # Square root
        sqrt_pattern = r'(?:square root of |sqrt of |√)(\d+(?:\.\d+)?)'
        match = re.search(sqrt_pattern, question_lower)
        if match:
            a = float(match.group(1))
            if a >= 0:
                result = a ** 0.5
                thought = f"Finding the square root: √{a} = {result}"
                return {
                    'answer': f"{result}",
                    'thought_process': [thought],
                    'calculation_steps': [f"√{a} = {result}"]
                }
        
        # Square
        square_pattern = r'(?:square of |square )(\d+(?:\.\d+)?)'
        match = re.search(square_pattern, question_lower)
        if match:
            a = float(match.group(1))
            result = a * a
            thought = f"Calculating the square: {a}² = {a} × {a} = {result}"
            return {
                'answer': f"{result}",
                'thought_process': [thought],
                'calculation_steps': [f"{a}² = {result}"]
            }
        
        # Factorial
        factorial_pattern = r'(?:factorial of |factorial )(\d+)'
        match = re.search(factorial_pattern, question_lower)
        if match:
            n = int(match.group(1))
            if n <= 10:  # Only do direct calculation for small factorials
                import math
                result = math.factorial(n)
                thought = f"Calculating factorial: {n}! = {result}"
                return {
                    'answer': f"{result}",
                    'thought_process': [thought],
                    'calculation_steps': [f"{n}! = {result}"]
                }
        
        return None
    
    def _needs_complex_reasoning(self, question: str) -> bool:
        """Determine if a question needs complex reasoning"""
        complex_keywords = [
            'solve', 'equation', 'quadratic', 'probability', 'statistics',
            'mean', 'median', 'standard deviation', 'variance',
            'prime factors', 'fibonacci', 'combination', 'permutation',
            'compound interest', 'loan', 'mortgage', 'investment',
            'area', 'volume', 'distance', 'geometry',
            'sin', 'cos', 'tan', 'trigonometry', 'radians', 'degrees'
        ]
        
        question_lower = question.lower()
        return any(keyword in question_lower for keyword in complex_keywords)
    
    def solve_optimized(self, question: str) -> Dict[str, Any]:
        """Optimized solve method with thought process tracking"""
        start_time = time.time()
        self._last_thought_process = []
        
        # Check cache first
        cache_key = question.lower().strip()
        if cache_key in self._calculation_cache:
            self._metrics['cache_hits'] += 1
            end_time = time.time()
            cached_data = self._calculation_cache[cache_key]
            
            if isinstance(cached_data, dict):
                return {
                    **cached_data,
                    'response_time': end_time - start_time,
                    'cache_hit': True,
                    'method': 'cache'
                }
            else:
                return {
                    'answer': cached_data,
                    'response_time': end_time - start_time,
                    'cache_hit': True,
                    'method': 'cache',
                    'thought_process': ['Retrieved from cache'],
                    'calculation_steps': []
                }
        
        try:
            # Try direct calculation first for simple problems
            direct_result = self._try_direct_calculation(question)
            if direct_result:
                end_time = time.time()
                response_time = end_time - start_time
                
                # Cache the full result
                self._calculation_cache[cache_key] = direct_result
                self._metrics['total_problems'] += 1
                self._update_average_response_time(response_time)
                
                return {
                    **direct_result,
                    'response_time': response_time,
                    'cache_hit': False,
                    'method': 'direct'
                }
            
            # Use agent for complex problems
            needs_reasoning = self._needs_complex_reasoning(question)
            
            if needs_reasoning:
                # Enable verbose mode for complex problems to show reasoning
                self.agent.verbose = True
                result = self.agent.invoke({"input": question})
                
                # Extract thought process from intermediate steps
                thought_process = []
                calculation_steps = []
                
                if 'intermediate_steps' in result:
                    for step in result['intermediate_steps']:
                        if len(step) >= 2:
                            action, observation = step[0], step[1]
                            thought_process.append(f"Action: {action.tool} with input: {action.tool_input}")
                            calculation_steps.append(f"{action.tool}({action.tool_input}) = {observation}")
                
                answer = result.get("output", "Error: No output generated")
                
                # Reset verbose mode
                self.agent.verbose = False
                
            else:
                # Simple agent call without verbose output
                result = self.agent.invoke({"input": question})
                answer = result.get("output", "Error: No output generated")
                thought_process = ["Used mathematical tools to solve the problem"]
                calculation_steps = [f"Result: {answer}"]
            
            end_time = time.time()
            response_time = end_time - start_time
            
            # Prepare result data
            result_data = {
                'answer': answer,
                'thought_process': thought_process,
                'calculation_steps': calculation_steps,
                'response_time': response_time,
                'cache_hit': False,
                'method': 'agent'
            }
            
            # Cache successful results
            if not answer.startswith("Error"):
                self._calculation_cache[cache_key] = {
                    'answer': answer,
                    'thought_process': thought_process,
                    'calculation_steps': calculation_steps
                }
            
            self._metrics['total_problems'] += 1
            self._update_average_response_time(response_time)
            
            return result_data
            
        except Exception as e:
            end_time = time.time()
            return {
                'answer': f"Error: {str(e)}",
                'response_time': end_time - start_time,
                'cache_hit': False,
                'method': 'error',
                'thought_process': [f"Error occurred: {str(e)}"],
                'calculation_steps': []
            }
    
    def solve(self, question: str) -> str:
        """Backward compatible solve method"""
        result = self.solve_optimized(question)
        return result['answer']
    
    def _update_average_response_time(self, response_time: float):
        """Update running average of response times"""
        current_avg = self._metrics['average_response_time']
        total_problems = self._metrics['total_problems']
        
        if total_problems == 1:
            self._metrics['average_response_time'] = response_time
        else:
            self._metrics['average_response_time'] = (
                (current_avg * (total_problems - 1) + response_time) / total_problems
            )
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get performance metrics"""
        cache_hit_rate = (
            self._metrics['cache_hits'] / max(self._metrics['total_problems'], 1) * 100
        )
        
        return {
            'total_problems_solved': self._metrics['total_problems'],
            'cache_hits': self._metrics['cache_hits'],
            'cache_hit_rate_percent': round(cache_hit_rate, 2),
            'average_response_time_seconds': round(self._metrics['average_response_time'], 3),
            'total_tools_available': len(self.tools)
        }
    
    def clear_cache(self):
        """Clear calculation cache"""
        self._calculation_cache.clear()
        self._metrics = {
            'total_problems': 0,
            'cache_hits': 0,
            'average_response_time': 0.0
        }
    
    def set_show_thoughts(self, show: bool):
        """Enable or disable thought process display"""
        self._show_thoughts = show
        self.agent.verbose = show
    
    def get_last_thought_process(self) -> list:
        """Get the thought process from the last calculation"""
        return self._last_thought_process


# Backward compatibility
MathsReACTAgent = OptimizedMathsReACTAgent


def main():
    """Optimized main function"""
    print("🚀 OPTIMIZED MATHS REACT AGENT")
    print("=" * 60)
    
    try:
        agent = OptimizedMathsReACTAgent()
        print(f"✅ Agent ready with {len(agent.tools)} optimized tools!")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return
    
    # Quick test
    test_problems = ["5 + 3", "square root of 16", "10 factorial"]
    
    for problem in test_problems:
        result = agent.solve_optimized(problem)
        print(f"\n{problem} = {result['answer']} ({result['response_time']:.3f}s, {result['method']})")
    
    print(f"\n📊 Performance: {agent.get_performance_metrics()}")


if __name__ == "__main__":
    main()