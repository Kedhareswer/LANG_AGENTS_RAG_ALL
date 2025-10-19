"""
Streamlit Web Interface for Advanced Maths ReACT Agent
"""
import streamlit as st
import sys
import os
from react_agent import OptimizedMathsReACTAgent
import time

# Page configuration with dark theme
st.set_page_config(
    page_title="🧮 Advanced Maths ReACT Agent",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/your-repo/math-react-agent',
        'Report a bug': 'https://github.com/your-repo/math-react-agent/issues',
        'About': "Advanced Mathematical ReACT Agent with AI-powered reasoning"
    }
)

# Enhanced Dark Mode CSS
st.markdown("""
<style>
    /* Dark theme variables */
    :root {
        --bg-primary: #0e1117;
        --bg-secondary: #1a1d23;
        --bg-tertiary: #262730;
        --text-primary: #fafafa;
        --text-secondary: #c9c9c9;
        --accent-primary: #00d4ff;
        --accent-secondary: #ff6b6b;
        --accent-success: #51cf66;
        --accent-warning: #ffd43b;
        --border-color: #3d4043;
    }
    
    /* Main app styling */
    .stApp {
        background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 100%);
        color: var(--text-primary);
    }
    
    /* Header styling */
    .main-header {
        font-size: 3.5rem;
        background: linear-gradient(45deg, var(--accent-primary), var(--accent-secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 700;
        text-shadow: 0 0 30px rgba(0, 212, 255, 0.3);
    }
    
    /* Problem box styling */
    .problem-box {
        background: linear-gradient(135deg, var(--bg-tertiary) 0%, rgba(0, 212, 255, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid var(--accent-primary);
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 212, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Solution box styling */
    .solution-box {
        background: linear-gradient(135deg, var(--bg-tertiary) 0%, rgba(81, 207, 102, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid var(--accent-success);
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(81, 207, 102, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Thought process box */
    .thought-box {
        background: linear-gradient(135deg, var(--bg-tertiary) 0%, rgba(255, 212, 59, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid var(--accent-warning);
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(255, 212, 59, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Error box styling */
    .error-box {
        background: linear-gradient(135deg, var(--bg-tertiary) 0%, rgba(255, 107, 107, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 1px solid var(--accent-secondary);
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(255, 107, 107, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: var(--bg-secondary);
        border-right: 1px solid var(--border-color);
    }
    
    /* Metrics cards */
    .metric-card {
        background: var(--bg-tertiary);
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid var(--border-color);
        margin: 0.5rem 0;
        text-align: center;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(45deg, var(--accent-primary), var(--accent-secondary));
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.4);
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        background: var(--bg-tertiary);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 10px;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: var(--bg-tertiary);
        border: 1px solid var(--border-color);
        border-radius: 10px;
    }
    
    /* Performance indicators */
    .perf-fast { color: var(--accent-success); }
    .perf-medium { color: var(--accent-warning); }
    .perf-slow { color: var(--accent-secondary); }
    
    /* Animated elements */
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.7; }
        100% { opacity: 1; }
    }
    
    .thinking {
        animation: pulse 1.5s infinite;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = None
if 'history' not in st.session_state:
    st.session_state.history = []
if 'show_thoughts' not in st.session_state:
    st.session_state.show_thoughts = True
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = True

def initialize_agent():
    """Initialize the optimized ReACT agent"""
    try:
        with st.spinner("🤖 Initializing Optimized Maths ReACT Agent..."):
            agent = OptimizedMathsReACTAgent()
            st.session_state.agent = agent
            st.success("✅ Optimized agent initialized successfully!")
            return True
    except Exception as e:
        st.error(f"❌ Error initializing agent: {str(e)}")
        return False

def solve_problem(question):
    """Solve a mathematical problem using the optimized agent with thought process"""
    if st.session_state.agent is None:
        st.error("❌ Agent not initialized. Please initialize first.")
        return None
    
    try:
        # Set thought process display based on user preference
        st.session_state.agent.set_show_thoughts(st.session_state.show_thoughts)
        
        with st.spinner("🤔 AI Agent is analyzing and solving..."):
            result = st.session_state.agent.solve_optimized(question)
            
            # Add to history with all details
            st.session_state.history.append({
                'question': question,
                'answer': result['answer'],
                'time': result['response_time'],
                'method': result['method'],
                'cache_hit': result['cache_hit'],
                'thought_process': result.get('thought_process', []),
                'calculation_steps': result.get('calculation_steps', [])
            })
            
            return result
    except Exception as e:
        st.error(f"❌ Error solving problem: {str(e)}")
        return None

# Main interface
st.markdown('<h1 class="main-header">🧮 Advanced Maths ReACT Agent</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🛠️ Agent Controls")
    
    # Initialize agent button
    if st.button("🚀 Initialize Agent", type="primary"):
        initialize_agent()
    
    # Agent status
    if st.session_state.agent is not None:
        st.success("🟢 Agent Ready")
    else:
        st.warning("🟡 Agent Not Initialized")
    
    st.divider()
    
    # Thought process controls
    st.header("🧠 AI Reasoning")
    st.session_state.show_thoughts = st.toggle(
        "Show Thought Process", 
        value=st.session_state.show_thoughts,
        help="Display the AI's reasoning steps and calculations"
    )
    
    if st.session_state.show_thoughts:
        st.info("💭 AI will show its reasoning process")
    else:
        st.info("⚡ AI will provide direct answers")
    
    st.divider()
    
    # Available tools
    st.header("🔧 Available Tools")
    
    tool_categories = {
        "🧮 Basic Operations": [
            "Addition", "Subtraction", "Multiplication", "Division",
            "Square", "Square Root", "Power", "Factorial", "Absolute Value"
        ],
        "📐 Trigonometry": [
            "Sine", "Cosine", "Tangent", "Degrees ↔ Radians"
        ],
        "🎲 Probability & Combinatorics": [
            "Combinations (nCr)", "Permutations (nPr)", "Binomial Probability"
        ],
        "🔢 Number Theory": [
            "GCD", "LCM", "Prime Check", "Prime Factors", "Fibonacci", "Euler's φ"
        ],
        "📊 Statistics": [
            "Mean", "Median", "Standard Deviation", "Variance", "Z-Score", "Normal PDF"
        ],
        "📐 Geometry": [
            "2D Distance", "Circle Area/Circumference", "Triangle Area", 
            "Sphere Volume", "Cylinder Volume"
        ],
        "🏦 Financial Math": [
            "Compound Interest", "Present Value", "Loan Payments"
        ],
        "🔬 Advanced": [
            "Quadratic Formula", "Matrix Determinant", "Logarithms"
        ]
    }
    
    for category, tools in tool_categories.items():
        with st.expander(category):
            for tool in tools:
                st.write(f"• {tool}")
    
    st.divider()
    
    # Example problems
    st.header("💡 Example Problems")
    
    example_categories = {
        "🧮 Basic": [
            "What is 15 + 27?",
            "Calculate the square root of 144",
            "What is 5 factorial?"
        ],
        "🎲 Probability": [
            "Calculate C(10,3) combinations",
            "What is the probability of getting exactly 3 heads in 5 coin flips?",
            "Find P(8,3) permutations"
        ],
        "📊 Statistics": [
            "Find the mean of 2,4,6,8,10",
            "Calculate standard deviation of 1,2,3,4,5",
            "What is the z-score of 85 with mean 80 and std dev 5?"
        ],
        "🔢 Number Theory": [
            "Is 97 a prime number?",
            "Find GCD of 48 and 18",
            "What are the prime factors of 60?"
        ],
        "📐 Geometry": [
            "Area of circle with radius 5",
            "Volume of sphere with radius 3",
            "Distance between points (1,2) and (4,6)"
        ],
        "🏦 Financial": [
            "Compound interest: $1000 at 5% for 3 years",
            "Monthly payment for $20000 loan at 6% for 60 months"
        ],
        "🔬 Advanced": [
            "Solve x² - 5x + 6 = 0",
            "Calculate 10th Fibonacci number",
            "Normal distribution PDF at x=1.5"
        ]
    }
    
    for category, examples in example_categories.items():
        with st.expander(category):
            for example in examples:
                if st.button(f"📝 {example}", key=f"example_{example}"):
                    if st.session_state.agent is not None:
                        st.session_state.selected_example = example
                    else:
                        st.error("Please initialize the agent first!")


# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🤔 Ask a Math Question")
    
    # Input methods
    input_method = st.radio(
        "Choose input method:",
        ["✍️ Type Question", "🎯 Select Example"],
        horizontal=True
    )
    
    question = ""
    
    if input_method == "✍️ Type Question":
        question = st.text_area(
            "Enter your mathematical problem:",
            placeholder="e.g., What is the square root of 256?",
            height=100
        )
    else:
        if 'selected_example' in st.session_state:
            question = st.session_state.selected_example
            st.info(f"Selected: {question}")
    
    # Solve button
    if st.button("🧮 Solve with AI Reasoning", type="primary", disabled=(not question or st.session_state.agent is None)):
        if question:
            result = solve_problem(question)
            
            if result:
                # Problem display
                st.markdown(f"""
                <div class="problem-box">
                    <h4>📝 Problem:</h4>
                    <p style="font-size: 1.1em; font-weight: 500;">{question}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Show thought process if enabled and available
                if st.session_state.show_thoughts and result.get('thought_process'):
                    st.markdown(f"""
                    <div class="thought-box">
                        <h4>🧠 AI Reasoning Process:</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    for i, thought in enumerate(result['thought_process'], 1):
                        st.markdown(f"**Step {i}:** {thought}")
                    
                    if result.get('calculation_steps'):
                        st.markdown("**Calculations:**")
                        for step in result['calculation_steps']:
                            st.code(step, language="text")
                
                # Solution display
                performance_color = "perf-fast" if result['response_time'] < 1 else "perf-medium" if result['response_time'] < 5 else "perf-slow"
                method_icon = "🎯" if result['cache_hit'] else "⚡" if result['method'] == 'direct' else "🤖"
                
                st.markdown(f"""
                <div class="solution-box">
                    <h4>✅ Solution:</h4>
                    <p style="font-size: 1.3em; font-weight: 600; color: var(--accent-success);">{result['answer']}</p>
                    <div style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--border-color);">
                        <small class="{performance_color}">
                            {method_icon} Solved in {result['response_time']:.3f}s using {result['method']} method 
                            {'(cached result)' if result['cache_hit'] else '(fresh calculation)'}
                        </small>
                    </div>
                </div>
                """, unsafe_allow_html=True)

with col2:
    st.header("📊 AI Performance Dashboard")
    
    if st.session_state.agent is not None:
        # Status metrics in cards
        st.markdown("""
        <div class="metric-card">
            <h3>🤖 Agent Status</h3>
            <p style="color: var(--accent-success); font-size: 1.2em;">Optimized & Ready</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <h3>🔧 Available Tools</h3>
            <p style="color: var(--accent-primary); font-size: 1.2em;">24 Mathematical Tools</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.history:
            last_entry = st.session_state.history[-1]
            
            # Performance indicator color
            time_color = "var(--accent-success)" if last_entry['time'] < 1 else "var(--accent-warning)" if last_entry['time'] < 5 else "var(--accent-secondary)"
            
            st.markdown(f"""
            <div class="metric-card">
                <h3>⏱️ Last Response Time</h3>
                <p style="color: {time_color}; font-size: 1.2em;">{last_entry['time']:.3f}s</p>
            </div>
            """, unsafe_allow_html=True)
            
            method_colors = {
                'direct': 'var(--accent-success)',
                'cache': 'var(--accent-primary)', 
                'agent': 'var(--accent-warning)',
                'error': 'var(--accent-secondary)'
            }
            
            st.markdown(f"""
            <div class="metric-card">
                <h3>🎯 Last Method</h3>
                <p style="color: {method_colors.get(last_entry['method'], 'var(--text-primary)')}; font-size: 1.2em;">{last_entry['method'].title()}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Performance metrics
            col2a, col2b = st.columns(2)
            with col2a:
                if st.button("📈 Performance Stats", use_container_width=True):
                    metrics = st.session_state.agent.get_performance_metrics()
                    st.json(metrics)
            
            with col2b:
                if st.button("🗑️ Clear Cache", use_container_width=True):
                    st.session_state.agent.clear_cache()
                    st.success("Cache cleared!")
        
        # Real-time performance chart (if history exists)
        if len(st.session_state.history) > 1:
            st.subheader("📈 Response Time Trend")
            
            import pandas as pd
            import plotly.express as px
            
            # Create performance chart
            df = pd.DataFrame([
                {
                    'Problem': i+1,
                    'Response Time (s)': entry['time'],
                    'Method': entry['method']
                }
                for i, entry in enumerate(st.session_state.history[-10:])  # Last 10 problems
            ])
            
            fig = px.line(df, x='Problem', y='Response Time (s)', 
                         color='Method', 
                         title="Response Time Trend",
                         template="plotly_dark")
            
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='white'
            )
            
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.markdown("""
        <div class="metric-card">
            <h3>🤖 Agent Status</h3>
            <p style="color: var(--accent-secondary); font-size: 1.2em;">Not Ready</p>
        </div>
        """, unsafe_allow_html=True)

# History section
if st.session_state.history:
    st.header("📚 Problem History")
    
    # Clear history button
    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.rerun()
    
    # Display history with enhanced details
    for i, item in enumerate(reversed(st.session_state.history[-10:])):  # Show last 10
        cache_indicator = "🎯" if item.get('cache_hit', False) else "🆕"
        method_indicator = "⚡" if item.get('method') == 'direct' else "🤖" if item.get('method') == 'agent' else "💾"
        
        # Performance color coding
        time_class = "perf-fast" if item['time'] < 1 else "perf-medium" if item['time'] < 5 else "perf-slow"
        
        with st.expander(f"{cache_indicator} {method_indicator} Problem {len(st.session_state.history) - i}: {item['question'][:50]}..."):
            st.markdown(f"**Question:** {item['question']}")
            st.markdown(f"**Answer:** `{item['answer']}`")
            
            # Show thought process if available
            if item.get('thought_process') and st.session_state.show_thoughts:
                st.markdown("**AI Reasoning:**")
                for j, thought in enumerate(item['thought_process'], 1):
                    st.markdown(f"  {j}. {thought}")
            
            # Show calculation steps if available
            if item.get('calculation_steps'):
                st.markdown("**Calculations:**")
                for step in item['calculation_steps']:
                    st.code(step, language="text")
            
            # Performance metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Response Time", f"{item['time']:.3f}s")
            with col2:
                st.metric("Method", item.get('method', 'unknown').title())
            with col3:
                st.metric("Cache", 'Hit' if item.get('cache_hit', False) else 'Miss')

# Enhanced Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: var(--text-secondary); padding: 2rem 0;">
    <h4 style="color: var(--accent-primary); margin-bottom: 1rem;">🧮 Advanced Maths ReACT Agent</h4>
    <p style="margin: 0.5rem 0;">Powered by LangChain & OpenRouter • Enhanced with AI Reasoning</p>
    <p style="margin: 0.5rem 0;">Model: z-ai/glm-4.5-air:free • Built with Streamlit</p>
    <div style="margin-top: 1.5rem; padding-top: 1rem; border-top: 1px solid var(--border-color);">
        <p style="font-size: 0.9em; color: var(--text-secondary);">
            🚀 Optimized for speed • 🧠 AI-powered reasoning • 📊 Real-time performance tracking
        </p>
    </div>
</div>
""", unsafe_allow_html=True)