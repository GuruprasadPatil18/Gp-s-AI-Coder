import streamlit as st
import ollama

# --- App Configuration ---
st.set_page_config(
    page_title="Gp's AI Coder", 
    page_icon="🤖",
    layout="wide",
)

# --- MODEL CONFIGURATION ---
APP_MODEL = "phi3:instruct"


# --- MODERN CSS (Title, Footer, and Tabs) ---
MODERN_CSS = """
<style>
    /* --- Main App Font and Background --- */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #0d1117; 
        color: #c9d1d9; 
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Roboto", "Oxygen", "Ubuntu", "Cantarell", "Fira Sans", "Droid Sans", "Helvetica Neue", sans-serif;
    }
    
    /* --- Sidebar is gone --- */
    [data-testid="stSidebar"] {
        display: none;
    }

    /* --- Style the Title (BIGGER & CENTERED) --- */
    [data-testid="stAppViewContainer"] h1 {
        text-align: center;
        width: 100%; /* Ensure it takes full width to center text */
        font-weight: 800;
        font-size: 3.5em; 
        letter-spacing: -1.5px;
        color: #FFFFFF; 
    }
    
    /* --- Center & Style the Caption (BIGGER SUBLINE) --- */
    [data-testid="stAppViewContainer"] [data-testid="stCaption"] {
        text-align: center;
        width: 100%; /* Ensure it takes full width to center text */
        color: #8b949e;
        font-size: 1.1em; /* Make it bigger */
        padding-bottom: 10px; /* Add space below it */
    }

    /* --- Containers (The "Cards") --- */
    [data-testid="stVerticalBlock"] [data-testid="stVerticalBlock"] [data-testid="stVerticalBlock"] > [data-testid="stVerticalBlock"] {
        border-color: #30363d; 
        border-radius: 8px; 
    }

    /* --- Buttons --- */
    [data-testid="stButton"] > button {
        background-color: #238636; 
        color: white;
        border: 1px solid #2ea043;
        border-radius: 6px;
        transition: all 0.2s ease;
        font-weight: 600;
    }
    [data-testid="stButton"] > button:hover {
        background-color: #2ea043;
        border: 1px solid #c9d1d9;
    }

    /* --- Text Areas & Selectbox --- */
    [data-testid="stTextArea"] textarea, [data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: #0d1117;
        color: #c9d1d9;
        border: 1px solid #30363d;
        border-radius: 6px;
    }
    
    /* --- Tabs Enhancement --- */
    [data-baseweb="tab"] {
        font-size: 1em;
        font-weight: 500;
        color: #8b949e; 
        background-color: #161b22;
        border-top-left-radius: 6px;
        border-top-right-radius: 6px;
        border-bottom: 2px solid #30363d;
        transition: all 0.2s ease;
    }
    [data-baseweb="tab"][aria-selected="true"] {
        color: #c9d1d9;
        background-color: #0d1117;
        border-bottom-color: #58a6ff; 
        font-weight: 600;
    }
    [data-baseweb="tab"]:hover {
        color: #c9d1d9;
        background-color: #161b22;
        border-bottom-color: #58a6ff80;
    }

    /* --- Info Boxes --- */
    [data-testid="stAlert"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 6px;
    }
    
    /* --- Footer Style --- */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #0d1117; /* Match app background */
        color: #8b949e; /* Inactive text color */
        text-align: center;
        padding: 10px;
        font-size: 0.9em;
        border-top: 1px solid #30363d; /* Add a subtle top border */
    }
</style>
"""
st.markdown(MODERN_CSS, unsafe_allow_html=True)


# --- Main App ---
st.title("Gp's AI Coder") 
st.caption(f"Your all-in-one assistant for coding. | Using: **{APP_MODEL}**")

# --- Check if Ollama is running and model is available ---
try:
    ollama.show(APP_MODEL)
except Exception as e:
    st.error(f"Error loading model '{APP_MODEL}'.")
    st.error(f"Please make sure Ollama is running and you have pulled the model with:")
    st.code(f"ollama pull {APP_MODEL}", language="bash")
    st.stop()


# --- Main Tabbed Interface ---
tab1, tab2, tab3 = st.tabs([
    "**1. Code Generator**",
    "**2. Code Review & Fix**",
    "**3. Code Modifier**"
])


# --- Helper Function to Stream Response ---
def stream_ollama_response(messages):
    """
    Streams the response from Ollama and displays it in Streamlit.
    """
    try:
        stream = ollama.chat(
            model=APP_MODEL, 
            messages=messages,
            stream=True
        )
        st.write_stream(chunk['message']['content'] for chunk in stream)
    except Exception as e:
        st.error(f"An error occurred while communicating with Ollama: {e}")


# --- Tab 1: Code Generator ---
with tab1:
    with st.container(border=True):
        st.header("Code Generator")
        st.markdown("Tell the AI what you want to build. Be as specific as possible.")

        col1, col2 = st.columns(2)
        with col1:
            language = st.selectbox(
                "Select Language",
                ("Python", "JavaScript", "SQL", "Java", "C++", "Go", "Rust", "Plain Text"),
                key="gen_lang"
            )
            request = st.text_area("Your Request:", height=200, placeholder="e.g., A Python function to read a CSV file using pandas")
        with col2:
            st.markdown("**Example Prompts:**")
            st.info(
                """
                * "A JavaScript function to fetch data from an API and handle errors."
                * "A complete Python FastAPI endpoint for user login."
                * "An SQL query to find the top 5 customers by sales from a 'orders' table."
                """
            )
        
        if st.button("Generate Code", type="primary", key="gen_button"):
            if not request:
                st.warning("Please enter a request.")
            else:
                system_prompt = f"""
                You are an expert {language} programmer. Your task is to generate complete, correct, and well-explained code based on the user's request.
                
                Respond with two parts:
                1.  The complete code block, formatted correctly in a {language} markdown block.
                2.  A detailed, step-by-step explanation of how the code works.
                """
                messages = [
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': request}
                ]
                
                st.markdown("---")
                st.subheader("🤖 AI-Generated Code & Explanation")
                with st.spinner("The AI is thinking..."):
                    stream_ollama_response(messages)


# --- Tab 2: Code Review & Fix ---
with tab2:
    with st.container(border=True):
        st.header("Code Review & Fix")
        st.markdown("Paste your code and the AI will analyze it for bugs, errors, and best practices.")

        language_review = st.selectbox(
            "Select Language",
            ("Python", "JavaScript", "SQL", "Java", "C++", "Go", "Rust", "Plain Text"),
            key="review_lang"
        )
        
        code_to_review = st.text_area(
            "Paste your code here:", 
            height=300, 
            placeholder="""
# Example of messy Python code:
def add(x,y):
    result =x+y
    print("The result is " + str(result))
    return result
"""
        )
        
        if st.button("Review & Fix Code", type="primary", key="review_button"):
            if not code_to_review:
                st.warning("Please paste your code.")
            else:
                system_prompt = f"""
                You are a senior code reviewer and {language_review} expert. Your task is to analyze the user's code.
                
                Provide a 3-part response:
                1.  **Analysis:** Clearly identify any bugs, errors, or bad practices.
                2.  **Corrected Code:** Provide the fully corrected, clean, and optimized code, in a {language_review} markdown block.
                3.  **Explanation:** Explain in detail *what* was wrong and *why* your new code is better.
                """
                messages = [
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': code_to_review}
                ]
                
                st.markdown("---")
                st.subheader("🤖 AI Code Review")
                with st.spinner("The AI is analyzing your code..."):
                    stream_ollama_response(messages)

# --- Tab 3: Code Modifier ---
with tab3:
    with st.container(border=True):
        st.header("Code Modifier")
        st.markdown("Provide your code and tell the AI how you want to change it.")
        
        col1, col2 = st.columns(2)
        with col1:
            language_modify = st.selectbox(
                "Select Language",
                ("Python", "JavaScript", "SQL", "Java", "C++", "Go", "Rust", "Plain Text"),
                key="mod_lang"
            )
            original_code = st.text_area(
                "Your Original Code:", 
                height=300, 
                placeholder="Paste the code you want to modify..."
            )
        with col2:
            st.empty() # Just for spacing
            modification_request = st.text_area(
                "Your Modification Request:", 
                height=300,
                placeholder="e.g., Add error handling for division by zero.\n e.g., Convert this from a function to a class.\n e.g., Add type hints to this function."
            )

        if st.button("Modify Code", type="primary", key="mod_button"):
            if not original_code or not modification_request:
                st.warning("Please provide both your original code and a modification request.")
            else:
                system_prompt = f"""
                You are an expert {language_modify} programmer. The user will provide a piece of code and a specific request to modify it.
                
                Your task is to:
                1.  Provide the new, fully modified code block.
                2.  Briefly explain the changes you made to fulfill the request.
                
                ---
                **USER'S ORIGINAL CODE:**
                ```{language_modify}
                {original_code}
                ```
                ---
                """
                messages = [
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': f"**MY MODIFICATION REQUEST:** {modification_request}"}
                ]
                
                st.markdown("---")
                st.subheader("🤖 AI-Modified Code")
                with st.spinner("The AI is modifying your code..."):
                    stream_ollama_response(messages)

# --- Add the Footer ---
st.markdown(
    "<div class='footer'>© 2025 Guruprasad | All Rights Reserved.</div>", 
    unsafe_allow_html=True
)