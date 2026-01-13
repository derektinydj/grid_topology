import streamlit as st
import os

# Page configuration
st.set_page_config(
    page_title="Network Optimization Tool",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load custom CSS
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css('style.css')

# Title
st.markdown('<h1 class="main-title">Grid Topology Optimization</h1>', unsafe_allow_html=True)

# Feeder selector at the top
st.markdown('<p class="feeder-label">Feeder</p>', unsafe_allow_html=True)
feeder = st.selectbox(
    "Feeder",
    ["Example Feeder A"],
    label_visibility="collapsed"
)

st.markdown('<div class="top-spacer"></div>', unsafe_allow_html=True)

# Initialize session state
if 'current_html' not in st.session_state:
    st.session_state.current_html = "unfused_laterals_800k.html"
if 'description' not in st.session_state:
    st.session_state.description = "Displaying unfused laterals optimization with $800k budget. This analysis identifies potential lateral connections that could improve network efficiency."
if 'analysis_type' not in st.session_state:
    st.session_state.analysis_type = "Identify Unfused Laterals"
if 'budget' not in st.session_state:
    st.session_state.budget = "800k"

# Create two columns with 2:1 ratio
col1, col2 = st.columns([2, 1])

# Left column - Iframe display
with col1:
    iframe_container = st.container()
    with iframe_container:
        if st.session_state.current_html:
            # Check if the file actually exists
            if os.path.exists(st.session_state.current_html):
                # Display the HTML file in an iframe
                with open(st.session_state.current_html, 'r') as f:
                    html_content = f.read()
                st.components.v1.html(html_content, height=680, scrolling=True)
            else:
                # Display error message if file not found
                st.markdown(f'''
                    <div class="error-placeholder">
                        <div class="error-icon">⚠️</div>
                        <h2>File Not Found</h2>
                        <p>The file <strong>{st.session_state.current_html}</strong> could not be found.</p>
                        <p>Please ensure the HTML files are in the same directory as this script.</p>
                    </div>
                ''', unsafe_allow_html=True)
        else:
            # Placeholder when no file is selected
            st.markdown('''
                <div class="placeholder">
                </div>
            ''', unsafe_allow_html=True)

# Right column - Controls
with col2:
    with st.container():
        st.markdown('<h2 class="control-header">Optimization Parameters</h2>', unsafe_allow_html=True)
        
        # Dropdown selector
        st.markdown('<p class="input-label">Analysis Type</p>', unsafe_allow_html=True)
        analysis_type = st.selectbox(
            "Analysis Type",
            ["Identify Unfused Laterals", "Identify ATR Loops", "Identify All"],
            index=["Identify Unfused Laterals", "Identify ATR Loops", "Identify All"].index(st.session_state.analysis_type),
            label_visibility="collapsed",
            key="analysis_selector"
        )
        st.session_state.analysis_type = analysis_type
        
        # Budget slider
        st.markdown('<p class="input-label">Budget ($)</p>', unsafe_allow_html=True)
        budget_options = ["800k", "1.4M", "2.0M"]
        budget_values = [800000, 1400000, 2000000]
        
        budget_index = st.select_slider(
            "Budget",
            options=range(len(budget_options)),
            value=budget_options.index(st.session_state.budget),
            format_func=lambda x: budget_options[x],
            label_visibility="collapsed",
            key="budget_slider"
        )
        
        budget = budget_options[budget_index]
        st.session_state.budget = budget
        
        st.markdown('<br>', unsafe_allow_html=True)
        
        # Optimize button
        if st.button("Run Optimization", use_container_width=True, type="primary", key="optimize_button"):
            # Map selections to file names
            file_mapping = {
                ("Identify Unfused Laterals", "800k"): ("unfused_laterals_800k.html", 
                    "Displaying unfused laterals optimization with $800k budget. This analysis identifies potential lateral connections that could improve network efficiency."),
                ("Identify Unfused Laterals", "1.4M"): ("unfused_laterals_1.4M.html",
                    "Displaying unfused laterals optimization with $1.4M budget. Increased budget allows for more comprehensive lateral fusion opportunities."),
                ("Identify Unfused Laterals", "2.0M"): ("unfused_laterals_2.0M.html",
                    "Displaying unfused laterals optimization with $2.0M budget. Maximum budget enables identification of all viable lateral fusion projects."),
                ("Identify ATR Loops", "800k"): ("atr_loops_800k.html",
                    "Displaying ATR loop analysis with $800k budget. This view highlights automatic transfer recloser loops for enhanced reliability."),
                ("Identify ATR Loops", "1.4M"): ("atr_loops_1.4M.html",
                    "Displaying ATR loop analysis with $1.4M budget. Additional funding enables more loop configurations for improved service continuity."),
                ("Identify ATR Loops", "2.0M"): ("atr_loops_2.0M.html",
                    "Displaying ATR loop analysis with $2.0M budget. Full budget implementation of optimal ATR loop configurations."),
                ("Identify All", "800k"): ("all_800k.html",
                    "Displaying comprehensive analysis with $800k budget. Shows both unfused laterals and ATR loops prioritized by cost-benefit ratio."),
                ("Identify All", "1.4M"): ("all_1.4M.html",
                    "Displaying comprehensive analysis with $1.4M budget. Enhanced view of all optimization opportunities across both categories."),
                ("Identify All", "2.0M"): ("all_2.0M.html",
                    "Displaying comprehensive analysis with $2.0M budget. Complete network optimization showing all identified improvements.")
            }
            
            file_key = (st.session_state.analysis_type, st.session_state.budget)
            if file_key in file_mapping:
                html_file, description = file_mapping[file_key]
                
                # Always set current_html and description, even if file doesn't exist
                # The left column will handle the error display
                st.session_state.current_html = html_file
                st.session_state.description = description
        
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        
        # Description box
        st.markdown('<h3 class="description-header">Current View</h3>', unsafe_allow_html=True)
        st.markdown(f'<div class="description-box">{st.session_state.description}</div>', 
                    unsafe_allow_html=True)