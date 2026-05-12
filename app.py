import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import calendar


API_URL = "http://localhost:8000"

st.title("Expense Management System")


#Tabs
tab1, tab2,tab3 = st.tabs(["Add/Update","Analytics by Category","Analytics by Months"])


with tab1:

    selected_date = st.date_input("Enter Date",datetime(2024,8,3),label_visibility="collapsed")
    response = requests.get(f"{API_URL}/expenses/{selected_date}")

    if response.status_code==200:
        existing_expenses = response.json()
        
    else:
        st.error("Failed to retrieve expenses")
        existing_expenses = []

    categories =["Rent","Food","Shopping","Entertainment","Other"]
    with st.form (key="expense_form"):
        col1,col2,col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("Category")
        with col3:
            st.subheader("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = float(existing_expenses[i]['amount'])
                category = existing_expenses[i]['category']
                notes = existing_expenses[i]['notes']
              
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1,col2,col3 = st.columns(3)
            with col1:
               amount_input =  st.number_input(label="Amount",min_value = 0.0,step=1.0,value=amount,key=f"amount_{i}_{selected_date}",label_visibility="collapsed")
            with col2:
               category_input =  st.selectbox(label="Category",options=categories,index= categories.index(category),key=f"category_{i}_{selected_date}",label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label="Notes",value=notes,key = f"notes_{i}_{selected_date}",label_visibility="collapsed")
        
            expenses.append({
                'amount' : amount_input,
                'category' : category_input,
                'notes' : notes_input
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense['amount'] >0 ]
            ressponse = requests.post(f"{API_URL}/expenses/{selected_date}",json= filtered_expenses)

            if response.status_code ==200:
                st.success("Expenses updated successfully!.......")
            else:
                st.error("Failed to update expenses")

            pass

with tab2:
    col1,col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date",datetime(2024,8,1))
    
    with col2:
        end_date = st.date_input("End Date",datetime(2024,8,5))
    
    if st.button("Get Analytics"):
       payload = {
           
           "start_date" : start_date.strftime("%Y-%m-%d"),
           "end_date" : end_date.strftime("%Y-%m-%d")
       } 
       response = requests.post(f"{API_URL}/analytics/",json=payload)
       response = response.json()

       data = {
           "Category": list(response.keys()),
           "Total": [response[category]["total"] for category in response],
           "Percentage" : [response[category]["percentage"] for category in response]
       }

       df = pd.DataFrame(data)
       df_sorted = df.sort_values(by="Percentage",ascending=False)

       st.title("Expenses breakdown by Category")
       st.bar_chart(data=df_sorted.set_index("Category")['Percentage'])

       df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
       df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)
       


       st.table(df_sorted)

with tab3:
    
    if st.button("Get Months Analytics"):
       
       response = requests.get(f"{API_URL}/analytics_by_month")
       response = response.json()

       
       

       df = pd.DataFrame(response)

            # Sort by month ascending
       df = df.sort_values(by="month")
    

        # Add month name column
       df["month_name"] = df["month"].apply(lambda x: calendar.month_name[x])

        # Rearrange columns
       df = df[["month", "month_name", "total"]]

       st.subheader("Monthly Expense Summary")
       st.dataframe(df, use_container_width=True)

       st.subheader("Monthly Expense Bar Chart")
       st.bar_chart(
            data=df,
            x="month_name",
            y="total"
        )

    else:
        st.error("Failed to fetch monthly analytics")    





