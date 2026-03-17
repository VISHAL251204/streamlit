import pandas as pd
import streamlit as st
import numpy as np 

data=pd.DataFrame(np.random.randn(20,3),columns=["col1","col2","col3"])
st.dataframe(data)
st.line_chart(data)
st.area_chart(data)
st.bar_chart(data)
st.scatter_chart(data)

# option=st.sidebar.selectbox("Select a column to display",data.columns)

# st.write(data[option])

col1,col2,col3=st.columns(3) 

with col1:
    st.header("Line Chart")
    st.write(data["col1"])
    st.line_chart(data)

with col2:
    st.header("Bar Chart")
    st.write(data["col2"])
    st.bar_chart(data)

with col3:
    st.header("Area Chart")
    st.write(data["col3"])
    st.area_chart(data) 
