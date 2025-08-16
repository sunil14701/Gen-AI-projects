
# Simple plain code without CSS
"""import streamlit as st
from langchain_helper import generate_restaurant_name_and_items

st.title("Restaurant Name Generator")

# Sidebar for cuisine selection
cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "Italian", "Mexican", "Pakistani", "American"))

# Button to trigger generation
if st.sidebar.button("Show Restaurant"):
    if cuisine:
        response = generate_restaurant_name_and_items(cuisine)
        st.header(response["restaurant_name"])

        st.write("**---Menu Items---**")
        menu = response["menu"].split(",")
        for item in menu:
            st.write("-", item.strip())
    else:
        st.warning("Please select a cuisine first.")
"""

import streamlit as st
from langchain_helper import generate_restaurant_name_and_items

# Inject custom CSS
st.markdown("""
    <style>
        .main {
            background-color: #f8f9fa;
        }
        .centered {
            text-align: center;
        }
        .title {
            color: #ff4b4b;
            font-size: 36px;
            font-weight: bold;
            font-family: 'Segoe UI', sans-serif;
        }
        .restaurant-name {
            font-size: 28px;
            font-weight: 600;
            margin-top: 20px;
        }
        .menu-title {
            font-size: 22px;
            font-weight: bold;
            margin-top: 30px;
            margin-bottom: 20px;
        }
        .menu-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 15px;
        }
        .menu-item {
            background-color: #ffffff;
            border: 1px solid #dddddd;
            border-radius: 25px;
            padding: 10px 20px;
            font-size: 18px;
            box-shadow: 2px 2px 6px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }
        .menu-item:hover {
            transform: scale(1.05);
            border-color: #ff4b4b;
        }
        .stButton > button {
            background-color: #ff4b4b;
            color: white;
            border: None;
            padding: 8px 20px;
            border-radius: 5px;
        }
        .stButton > button:hover {
            background-color: #e03e3e;
        }
    </style>
""", unsafe_allow_html=True)

# Centered title
st.markdown("<div class='centered title'>🍽️ Restaurant Name Generator</div>", unsafe_allow_html=True)

# Sidebar input
cuisine = st.sidebar.selectbox(
    "Pick a Cuisine",
    ("Indian", "Italian", "Mexican", "Pakistani", "American")
)
show = st.sidebar.button("Show Restaurant")

# Display output
if show and cuisine:
    response = generate_restaurant_name_and_items(cuisine)

    st.markdown(f"""
        <div class='centered restaurant-name'>{response["restaurant_name"]}</div>
        <div class='centered menu-title'>Menu Items</div>
    """, unsafe_allow_html=True)

    # Create HTML for menu items
    menu = response["menu"].split(",")
    menu_html = "<div class='menu-container'>"
    for item in menu:
        menu_html += f"<div class='menu-item'>{item.strip()}</div>"
    menu_html += "</div>"

    st.markdown(menu_html, unsafe_allow_html=True)

elif show and not cuisine:
    st.warning("Please select a cuisine.")
