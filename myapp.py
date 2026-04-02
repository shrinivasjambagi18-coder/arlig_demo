import streamlit as st
import pandas as pd

# ---- APP TITLE ----
st.title("📊 Data Explorer App")
st.write("Upload any CSV file and explore your data instantly!")

# ---- SIDEBAR FILE UPLOAD ----
with st.sidebar:
    st.header("Upload File")
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # ---- Creation of TABS ----
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Overview", 
        "🗂 Schema", 
        "📈 Statistics", 
        "👀 Preview", 
        "📉 Charts"
    ])

    # ==================
    # BLOCK 2 — OVERVIEW
    # ==================
    with tab1:
        st.subheader("Dataset Overview")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Rows", df.shape[0])
        col2.metric("Total Columns", df.shape[1])
        col3.metric("Missing Values", df.isnull().sum().sum())
        col4.metric("Duplicate Rows", df.duplicated().sum())

        st.subheader("Memory Usage")
        memory = df.memory_usage(deep=True).sum()
        st.metric("Total Memory", f"{memory / 1024:.2f} KB")

    # ==================
    # BLOCK 3 — SCHEMA
    # ==================
    with tab2:
        st.subheader("Schema Explorer")

        schema = pd.DataFrame({
            "Column Name": df.columns,
            "Data Type": df.dtypes.values,
            "Non-Null Count": df.notnull().sum().values,
            "Null Count": df.isnull().sum().values,
            "Null %": (df.isnull().sum().values / len(df) * 100).round(2)
        })

        st.dataframe(schema, use_container_width=True)

    # =====================
    # BLOCK 4 — STATISTICS
    # =====================
    with tab3:
        st.subheader("Numeric Columns — Statistics")
        st.dataframe(df.describe(), use_container_width=True)

        st.subheader("Categorical Columns — Top 5 Values")
        cat_cols = df.select_dtypes(include="object").columns
        if len(cat_cols) > 0:
            for col in cat_cols:
                st.write(f"*{col}*")
                st.dataframe(
                    df[col].value_counts().head(5).reset_index(),
                    use_container_width=True
                )
        else:
            st.info("No categorical columns found!")

        st.subheader("Missing Values per Column")
        missing = pd.DataFrame({
            "Column": df.columns,
            "Missing %": (df.isnull().sum().values / len(df) * 100).round(2)
        })
        st.dataframe(missing, use_container_width=True)

    # ==================
    # BLOCK 4 — PREVIEW
    # ==================
    with tab4:
        st.subheader("Data Preview")
        st.dataframe(df, use_container_width=True)

    # ==================
    # BLOCK 5 — CHARTS
    # ==================
    with tab5:
        st.subheader("Charts")

        # Numeric columns chart
        num_cols = df.select_dtypes(include="number").columns.tolist()
        if len(num_cols) > 0:
            st.write("*Histogram — Numeric Column*")
            selected_num = st.selectbox("Select numeric column:", num_cols)
            st.bar_chart(df[selected_num].value_counts().sort_index())
        else:
            st.info("No numeric columns found!")

        # Categorical columns chart
        cat_cols = df.select_dtypes(include="object").columns.tolist()
        if len(cat_cols) > 0:
            st.write("*Bar Chart — Categorical Column*")
            selected_cat = st.selectbox("Select categorical column:", cat_cols)
            chart_data = df[selected_cat].value_counts().head(10)
            st.bar_chart(chart_data)
        else:
            st.info("No categorical columns found!")

else:
    st.info("👈 Please upload a CSV file from the sidebar to get started!")
