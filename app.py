
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Retail Analytics",
    page_icon="🏪",
    layout="wide"
)

# ==========================================
# 2. DATA LOADER
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "retail_data.csv"
PRODUCTS_PATH = BASE_DIR / "products_df.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_data
def load_products():
    return pd.read_csv(PRODUCTS_PATH)


df = load_data()
products_df = load_products()


# ==========================================
# 3. DASHBOARD IMPORTS
# ==========================================

from dashboards.sales import show_sales_dashboard
from dashboards.promotions import show_promotion_dashboard
from dashboards.customer import show_customer_dashboard


# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🏪 Retail Analytics")

dashboard = st.sidebar.radio(
    "Select Dashboard",
    [
        "Sales Performance",
        "Customer Analytics",
        "Promotion Analysis"
    ]
)


# ==========================================
# 5. DASHBOARD ROUTING
# ==========================================

if dashboard == "Sales Performance":

    show_sales_dashboard(df)


elif dashboard == "Customer Analytics":

    show_customer_dashboard(df, products_df)


elif dashboard == "Promotion Analysis":

    show_promotion_dashboard(df)
