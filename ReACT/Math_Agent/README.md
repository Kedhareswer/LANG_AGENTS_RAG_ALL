# 🧮 Advanced Maths ReACT Agent

An intelligent mathematical problem-solving agent built with LangChain that can perform various mathematical operations using a ReACT (Reasoning and Acting) approach.

## 🌟 Features

### Mathematical Tools
- **Basic Operations**: Addition, Subtraction, Multiplication, Division
- **Advanced Operations**: Square, Square Root, Power, Factorial
- **Trigonometry**: Sine, Cosine, Tangent (with degree/radian conversion)
- **Other Functions**: Absolute value, Logarithms

### Agent Capabilities
- Step-by-step reasoning using ReACT methodology
- Tool selection and execution
- Error handling and validation
- Interactive problem solving
- Web interface with Streamlit

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   - Add your OpenRouter API key to `.env` file:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
   ```

3. **Choose Your Interface**

### 🖥️ Command Line Interfaces

**Interactive Agent (Recommended)**
```bash
python interactive_agent.py
```

**Basic ReACT Agent**
```bash
python react_agent.py
```

**Simple LangChain Example**
```bash
python simple_example.py
```

### 🌐 Web Interface (Streamlit)

**Launch Streamlit App**
```bash
python run_streamlit.py
```
or
```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

## 📱 Usage Examples

### Command Line
```
🤔 Enter your math problem: What is the square root of 144?
🤖 Agent working...
✅ Answer: The square root of 144 is 12.0
```

### Web Interface
- Clean, intuitive interface
- Real-time problem solving
- Problem history tracking
- Example problems to get started
- Visual feedback and status indicators

## 🔧 Available Tools (35+ Mathematical Operations)

### 🧮 Basic Operations
| Tool | Description | Example Input |
|------|-------------|---------------|
| Addition | Add two numbers | `5,3` |
| Subtraction | Subtract numbers | `10,4` |
| Multiplication | Multiply numbers | `6,7` |
| Division | Divide numbers | `20,4` |
| Square | Square a number | `8` |
| Square Root | Find square root | `64` |
| Power | Raise to power | `2,5` |
| Factorial | Calculate factorial | `5` |
| Absolute | Absolute value | `-15` |

### 📐 Trigonometry
| Tool | Description | Example Input |
|------|-------------|---------------|
| Sine | Sine function (radians) | `1.57` |
| Cosine | Cosine function (radians) | `0` |
| Tangent | Tangent function (radians) | `0.785` |
| Degrees to Radians | Convert units | `90` |

### 🎲 Probability & Combinatorics
| Tool | Description | Example Input |
|------|-------------|---------------|
| Combinations | Calculate nCr | `10,3` |
| Permutations | Calculate nPr | `8,3` |
| Binomial Probability | P(X=k) for binomial | `10,3,0.5` |

### 🔢 Number Theory
| Tool | Description | Example Input |
|------|-------------|---------------|
| GCD | Greatest Common Divisor | `48,18` |
| LCM | Least Common Multiple | `12,15` |
| Prime Check | Test if number is prime | `97` |
| Prime Factors | Find prime factorization | `315` |
| Fibonacci | nth Fibonacci number | `15` |
| Euler's Totient | φ(n) function | `12` |

### 📊 Statistics
| Tool | Description | Example Input |
|------|-------------|---------------|
| Mean | Arithmetic average | `1,2,3,4,5` |
| Median | Middle value | `1,2,3,4,5` |
| Standard Deviation | Population std dev | `1,2,3,4,5` |
| Variance | Population variance | `1,2,3,4,5` |
| Z-Score | Standard score | `85,80,5` |
| Normal PDF | Normal distribution PDF | `1.5,0,1` |

### 📐 Geometry
| Tool | Description | Example Input |
|------|-------------|---------------|
| 2D Distance | Distance between points | `1,2,4,6` |
| Circle Area | Area of circle | `5` |
| Circle Circumference | Circumference of circle | `5` |
| Triangle Area | Area of triangle | `10,8` |
| Sphere Volume | Volume of sphere | `4` |
| Cylinder Volume | Volume of cylinder | `3,8` |

### 🏦 Financial Mathematics
| Tool | Description | Example Input |
|------|-------------|---------------|
| Compound Interest | Future value calculation | `1000,0.05,3,12` |
| Present Value | Present value calculation | `1000,0.05,3` |
| Loan Payment | Monthly payment calculation | `25000,0.05,60` |

### 🔬 Advanced Mathematics
| Tool | Description | Example Input |
|------|-------------|---------------|
| Quadratic Formula | Solve ax²+bx+c=0 | `1,-5,6` |
| Logarithm | Log with custom base | `100,10` |
| Matrix Determinant 2x2 | 2×2 matrix determinant | `3,2,1,4` |

## 💡 Example Problems

### 🧮 Basic Operations
```
What is 123 + 456?
Calculate the square root of 2025
What is 8 factorial?
```

### 🎲 Probability & Statistics
```
Calculate C(10,3) combinations
What is the probability of getting exactly 3 heads in 5 coin flips?
Find the mean of 12,15,18,22,25,30
Calculate standard deviation of 2,4,6,8,10
What is the z-score of 85 with mean 80 and std dev 5?
```

### 🔢 Number Theory
```
Is 97 a prime number?
Find the prime factors of 315
Calculate GCD of 48 and 18
What is the 15th Fibonacci number?
```

### 📐 Geometry & Trigonometry
```
Calculate area of circle with radius 7
Find volume of sphere with radius 4
What is the distance between points (3,4) and (7,1)?
Find the sine of 30 degrees
```

### 🏦 Financial Mathematics
```
Calculate compound interest on $5000 at 6% for 3 years
What is the monthly payment for a $25000 loan at 5% for 60 months?
Find present value of $10000 received in 5 years at 4% rate
```

### 🔬 Advanced Problems
```
Solve the quadratic equation x² - 5x + 6 = 0
Calculate the determinant of matrix [[3,2],[1,4]]
Find normal distribution PDF at x=1.5 with mean=0, std=1
```

## 🏗️ Architecture

- **MathTools**: Core mathematical operations
- **ReACT Agent**: Reasoning and tool execution
- **LangChain Integration**: LLM orchestration
- **Tool Wrappers**: Input/output formatting
- **Streamlit UI**: Web interface
- **Interactive CLI**: Command-line interface

## ⚙️ Configuration

- **Model**: `z-ai/glm-4.5-air:free`
- **Provider**: OpenRouter
- **Temperature**: 0 (for consistent mathematical results)
- **Max Iterations**: 10
- **Verbose Mode**: Enabled for debugging

## 🛡️ Error Handling

The agent includes comprehensive error handling for:
- Invalid mathematical operations (division by zero, negative square roots)
- Input parsing errors
- Tool execution failures
- API communication issues
- Network connectivity problems

## 📁 Project Structure

```
ReACT/Math_Agent/
├── react_agent.py          # Main ReACT agent
├── interactive_agent.py    # Enhanced CLI interface
├── streamlit_app.py        # Web interface
├── math_tools.py          # Mathematical operations
├── simple_example.py      # Basic LangChain example
├── run_streamlit.py       # Streamlit launcher
├── requirements.txt       # Dependencies
├── .env                   # Environment variables
└── README.md             # This file
```

## 🤝 Contributing

Feel free to contribute by:
- Adding new mathematical tools
- Improving the UI/UX
- Enhancing error handling
- Adding more example problems
- Optimizing performance