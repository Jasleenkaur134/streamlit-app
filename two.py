# import streamlit as st
# import matplotlib.pyplot as plt
# import numpy as np
# import pandas as pd
# st.set_page_config(page_title="Sales dashboard",layout="wide")
# st.title("Advanced Sales Dashboard")
# uploaded_file=st.file_uploader("uploaded file",type=["csv"])

# if uploaded_file is not None:
#   df=pd.read_csv(uploaded_file)

      

# df["Order Date"]=pd.to_datetime(df["Order Date"])
# # sidebar filters
# st.sidebar.headers("filter options")
# Start_date=st.sidebar.date_input("start date",value=df["Order Date"].min())
# End_date=st.sidebar.date_input("end date",value=df["Order Date"].max())
# Region=st.sidebar.multiselect("Select Region",options=df["Region"].unique(),default=df["Region"].unique())
# Category=st.sidebar.multiselect("Select Category",options=df["Category"].unique(),default=df["Category"].unique())
#  # Filter Data
# # filtered_df = df[
# #         (df["Order Date"] >= pd.to_datetime(start_date)) &
# #         (df["Order Date"] <= pd.to_datetime(end_date)) &
# #         (df["Region"].isin(region)) &
# #         (df["Category"].isin(category))
# #     ]
# filtered_df=df[
#     (df["Order Date"]>=pd.to_datetime(Start_date))&
#     (df["End Date"]<=pd.to_datetime(End_date))&
#     (df["Region"].isin(Region))&
#     (df["category"].isin(Category))
#     ]
# # KPI
# # SECTION =================print("")
# total_sales = filtered_df["Sales"].sum()
# total_profit = filtered_df["Profit"].sum()
# total_orders = filtered_df.shape[0]

# profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

#     # Monthly Growth %
# filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M")
# monthly_sales = filtered_df.groupby("Month")["Sales"].sum().sort_index()

# if len(monthly_sales) > 1:
#         growth = ((monthly_sales.iloc[-1] - monthly_sales.iloc[-2]) /
#                   monthly_sales.iloc[-2]) * 100
# else:
#         growth = 0

# col1, col2, col3, col4, col5 = st.columns(5)

# col1.metric("Total Sales", f"₹ {total_sales:,.0f}")
# col2.metric("Total Profit", f"₹ {total_profit:,.0f}")
# col3.metric("Total Orders", total_orders)
# col4.metric("Profit Margin %", f"{profit_margin:.2f}%")
# col5.metric("Monthly Growth %", f"{growth:.2f}%")

# st.markdown("---")

#     # ================= MONTHLY SALES TREND =================
# st.subheader("📈 Monthly Sales Trend")

# monthly_sales_plot = monthly_sales.to_timestamp()

# fig1, ax1 = plt.subplots()
# ax1.plot(monthly_sales_plot.index, monthly_sales_plot.values)
# ax1.set_xlabel("Month")
# ax1.set_ylabel("Sales")
# st.pyplot(fig1)

#     # ================= YEARLY SALES =================
# st.subheader("📊 Yearly Sales Comparison")

# filtered_df["Year"] = filtered_df["Order Date"].dt.year
# yearly_sales = filtered_df.groupby("Year")["Sales"].sum()

# st.bar_chart(yearly_sales)

#     # ================= TOP PRODUCTS =================
# st.subheader("🏆 Top 5 Products")

# top_products =(
#     filtered_df.groupby("Product")["Sales"]
#     .sum()
#     .sort_values(ascending=False)
#         .head(5)
#     )

# # st.bar_chart(top_products)

# #     # ================= TOP CUSTOMERS =================
# # if "Customer Name" in filtered_df.columns:
# #         st.subheader("👥 Top 5 Customers")

# #         top_customers = (
# #             filtered_df.groupby("Customer Name")["Sales"]
# #             .sum()
# #             .sort_values(ascending=False)
# #             .head(5)
# #         )

# #         st.bar_chart(top_customers)

# #     # ================= TARGET VS ACTUAL =================
# # st.subheader("🎯 Target vs Actual")

# # target = st.number_input("Enter Monthly Sales Target:", min_value=0.0)

# # if target > 0:
# #         latest_month_sales = monthly_sales.iloc[-1] if len(monthly_sales) > 0 else 0
# #         achievement = (latest_month_sales / target) * 100

# #         st.write(f"Latest Month Sales: ₹ {latest_month_sales:,.0f}")
# #         st.write(f"Achievement: {achievement:.2f}%")

# #         if achievement >= 100:
# #             st.success("🎉 Target Achieved!")
# #         else:
# #             st.warning("⚠️ Target Not Achieved")

# # # ================= DATA TABLE =================
# # st.subheader("📋 Filtered Data")
# # st.dataframe(filtered_df)

# #     # Download
# # csv = filtered_df.to_csv(index=False).encode("utf-8")
# # st.download_button(
# #         "Download Filtered Data",
# #         csv,
# #         "filtered_sales.csv",
# #         "text/csv"
# #     )
# # else:
# # print("Error: No file selected or uploaded_file is None.") 
# import streamlit as st
# import matplotlib.pyplot as plt
# import pandas as pd

# st.set_page_config(page_title="Sales dashboard", layout="wide")
# st.title("Advanced Sales Dashboard")

# uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

# if uploaded_file is not None:

#     df = pd.read_csv(uploaded_file)
#     df["Order Date"] = pd.to_datetime(df["Order Date"])

#     # Sidebar
#     st.sidebar.header("Filter Options")

#     Start_date = st.sidebar.date_input(
#         "Start Date", value=df["Order Date"].min()
#     )
#     End_date = st.sidebar.date_input(
#         "End Date", value=df["Order Date"].max()
#     )

#     Region = st.sidebar.multiselect(
#         "Select Region",
#         options=df["Region"].unique(),
#         default=df["Region"].unique()
#     )

#     Category = st.sidebar.multiselect(
#         "Select Category",
#         options=df["Category"].unique(),
#         default=df["Category"].unique()
#     )

#     # Filter Data
#     filtered_df = df[
#         (df["Order Date"] >= pd.to_datetime(Start_date)) &
#         (df["Order Date"] <= pd.to_datetime(End_date)) &
#         (df["Region"].isin(Region)) &
#         (df["Category"].isin(Category))
#     ].copy()

#     # KPIs
#     total_sales = filtered_df["Sales"].sum()
#     total_profit = filtered_df["Profit"].sum()
#     total_orders = filtered_df.shape[0]
#     profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

#     filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M")
#     monthly_sales = filtered_df.groupby("Month")["Sales"].sum().sort_index()

#     growth = 0
#     if len(monthly_sales) > 1:
#         growth = ((monthly_sales.iloc[-1] - monthly_sales.iloc[-2])
#                   / monthly_sales.iloc[-2]) * 100

#     col1, col2, col3, col4, col5 = st.columns(5)
#     col1.metric("Total Sales", f"₹ {total_sales:,.0f}")
#     col2.metric("Total Profit", f"₹ {total_profit:,.0f}")
#     col3.metric("Total Orders", total_orders)
#     col4.metric("Profit Margin %", f"{profit_margin:.2f}%")
#     col5.metric("Monthly Growth %", f"{growth:.2f}%")

# st.subheader("📈 Monthly Sales Trend")

# monthly_sales_plot = monthly_sales.to_timestamp()
# fig1, ax1 = plt.subplots()
# ax1.plot(monthly_sales_plot.index, monthly_sales_plot.values, marker="o")
# ax1.set_xlabel("Month")
# ax1.set_ylabel("Sales")
# ax1.set_title("Monthly Sales Trend")
# plt.xticks(rotation=45)
# st.pyplot(fig1)


# # 2️⃣ Yearly Sales
# st.subheader("📊 Yearly Sales Comparison")

# filtered_df["Year"] = filtered_df["Order Date"].dt.year
# yearly_sales = filtered_df.groupby("Year")["Sales"].sum()

# fig2, ax2 = plt.subplots()
# ax2.bar(yearly_sales.index.astype(str), yearly_sales.values)
# ax2.set_xlabel("Year")
# ax2.set_ylabel("Sales")
# ax2.set_title("Yearly Sales")
# st.pyplot(fig2)


# # 3️⃣ Category-wise Sales
# st.subheader("🛒 Category-wise Sales")

# category_sales = filtered_df.groupby("Category")["Sales"].sum()

# fig3, ax3 = plt.subplots()
# ax3.bar(category_sales.index, category_sales.values)
# ax3.set_xlabel("Category")
# ax3.set_ylabel("Sales")
# ax3.set_title("Sales by Category")
# plt.xticks(rotation=45)
# st.pyplot(fig3)


# # 4️⃣ Region-wise Profit Pie Chart
# st.subheader("🌍 Region-wise Profit")

# region_profit = filtered_df.groupby("Region")["Profit"].sum()

# fig4, ax4 = plt.subplots()
# ax4.pie(region_profit.values, labels=region_profit.index, autopct="%1.1f%%")
# ax4.set_title("Profit by Region")
# st.pyplot(fig4)


#     # 5️⃣ Top 5 Products
# st.subheader("🏆 Top 5 Products")

# if "Product" in filtered_df.columns:
#         top_products = (
#             filtered_df.groupby("Product")["Sales"]
#             .sum()
#             .sort_values(ascending=False)
#             .head(5)
#         )

#         fig5, ax5 = plt.subplots()
#         ax5.bar(top_products.index, top_products.values)
#         ax5.set_xlabel("Product")
#         ax5.set_ylabel("Sales")
#         ax5.set_title("Top 5 Products")
#         plt.xticks(rotation=45)
#         st.pyplot(fig5)
#         # ---------------- DATA TABLE ----------------
# st.subheader("📋 Filtered Data")
# st.dataframe(filtered_df)

#     # Download Button
# csv = filtered_df.to_csv(index=False).encode("utf-8")
# st.download_button(
#         "Download Filtered Data",
#         csv,
#         "filtered_sales.csv",
#         "text/csv"
#     )
# else:
#     st.warning("Please upload a CSV file.")
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊 Advanced Sales Dashboard")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Convert Date
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # ---------------- SIDEBAR FILTERS ----------------
    st.sidebar.header("Filter Options")

    Start_date = st.sidebar.date_input(
        "Start Date", value=df["Order Date"].min()
    )
    End_date = st.sidebar.date_input(
        "End Date", value=df["Order Date"].max()
    )

    Region = st.sidebar.multiselect(
        "Select Region",
        options=df["Region"].unique(),
        default=df["Region"].unique()
    )

    Category = st.sidebar.multiselect(
        "Select Category",
        options=df["Category"].unique(),
        default=df["Category"].unique()
    )

    # ---------------- FILTER DATA ----------------
    filtered_df = df[
        (df["Order Date"] >= pd.to_datetime(Start_date)) &
        (df["Order Date"] <= pd.to_datetime(End_date)) &
        (df["Region"].isin(Region)) &
        (df["Category"].isin(Category))
    ].copy()

    # ---------------- KPIs ----------------
    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = filtered_df.shape[0]
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

    filtered_df["Month"] = filtered_df["Order Date"].dt.to_period("M")
    monthly_sales = filtered_df.groupby("Month")["Sales"].sum().sort_index()

    growth = 0
    if len(monthly_sales) > 1:
        growth = ((monthly_sales.iloc[-1] - monthly_sales.iloc[-2])
                  / monthly_sales.iloc[-2]) * 100

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Total Sales", f"₹ {total_sales:,.0f}")
    col2.metric("Total Profit", f"₹ {total_profit:,.0f}")
    col3.metric("Total Orders", total_orders)
    col4.metric("Profit Margin %", f"{profit_margin:.2f}%")
    col5.metric("Monthly Growth %", f"{growth:.2f}%")

    st.markdown("---")

    # ---------------- MATPLOTLIB CHARTS ----------------

    # 1️⃣ Monthly Sales Trend
    st.subheader("📈 Monthly Sales Trend")

    monthly_sales_plot = monthly_sales.to_timestamp()
    fig1, ax1 = plt.subplots()
    ax1.plot(monthly_sales_plot.index, monthly_sales_plot.values, marker="o")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Sales")
    ax1.set_title("Monthly Sales Trend")
    plt.xticks(rotation=45)
    st.pyplot(fig1)


    # 2️⃣ Yearly Sales
    st.subheader("📊 Yearly Sales Comparison")

    filtered_df["Year"] = filtered_df["Order Date"].dt.year
    yearly_sales = filtered_df.groupby("Year")["Sales"].sum()

    fig2, ax2 = plt.subplots()
    ax2.bar(yearly_sales.index.astype(str), yearly_sales.values)
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Sales")
    ax2.set_title("Yearly Sales")
    st.pyplot(fig2)


    # 3️⃣ Category-wise Sales
    st.subheader("🛒 Category-wise Sales")

    category_sales = filtered_df.groupby("Category")["Sales"].sum()

    fig3, ax3 = plt.subplots()
    ax3.bar(category_sales.index, category_sales.values)
    ax3.set_xlabel("Category")
    ax3.set_ylabel("Sales")
    ax3.set_title("Sales by Category")
    plt.xticks(rotation=45)
    st.pyplot(fig3)


    # 4️⃣ Region-wise Profit Pie Chart
    st.subheader("🌍 Region-wise Profit")

    region_profit = filtered_df.groupby("Region")["Profit"].sum()

    fig4, ax4 = plt.subplots()
    ax4.pie(region_profit.values, labels=region_profit.index, autopct="%1.1f%%")
    ax4.set_title("Profit by Region")
    st.pyplot(fig4)


    # 5️⃣ Top 5 Products
    st.subheader("🏆 Top 5 Products")

    if "Product" in filtered_df.columns:
        top_products = (
            filtered_df.groupby("Product")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )

        fig5, ax5 = plt.subplots()
        ax5.bar(top_products.index, top_products.values)
        ax5.set_xlabel("Product")
        ax5.set_ylabel("Sales")
        ax5.set_title("Top 5 Products")
        plt.xticks(rotation=45)
        st.pyplot(fig5)

    # ---------------- DATA TABLE ----------------
    st.subheader("📋 Filtered Data")
    st.dataframe(filtered_df)

    # Download Button
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Filtered Data",
        csv,
        "filtered_sales.csv",
        "text/csv"
    )

else:
    st.warning("⚠️ Please upload a CSV file first.")
