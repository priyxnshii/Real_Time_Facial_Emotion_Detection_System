import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("logs/emotion_log.csv")

st.title("Real-Time Facial Emotion Analytics Dashboard")

# Metrics
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Predictions",
        len(df)
    )

with col2:
    st.metric(
        "Average Confidence",
        f"{df['confidence'].mean():.2f}%"
    )

with col3:
    st.metric(
        "Average Brightness",
        f"{df['brightness'].mean():.2f}"
    )

# Most Common Emotion
st.subheader("Most Common Emotion")

st.write(
    df["emotion"].value_counts().idxmax()
)

# Emotion Distribution
st.subheader("Emotion Distribution")

emotion_counts = df["emotion"].value_counts()

fig, ax = plt.subplots()

emotion_counts.plot(
    kind="bar",
    ax=ax
)

st.pyplot(fig)

# Pie Chart
st.subheader("Emotion Share")

fig2, ax2 = plt.subplots()

emotion_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    ax=ax2
)

ax2.set_ylabel("")

st.pyplot(fig2)

# Raw Data
st.subheader("Logged Data")

st.dataframe(df)