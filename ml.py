import streamlit as st
import pickle
import numpy as np
import warnings

warnings.filterwarnings("ignore")

st.set_page_config(page_title="Marks Predictor", page_icon="🧑")
st.title("Students Mark Predictor")
st.write(
    "Enter the Hours (1-10) studied in a day and **Click Predict** to see the predicted marks"
)

# ========= Load The Model =========
def load_model(path: str = "model.pkl"):
    # DEBUG: tulis dalam UI supaya kita tahu function ni jalan
    st.write(f"Loading model from: {path}")
    with open(path, "rb") as f:
        model = pickle.load(f)
    st.write(f"Model loaded: {type(model)}")
    return model


try:
    model = load_model("model.pkl")
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# ========= Input =========
hours = st.number_input(
    label="Hours Studied",
    min_value=1.0,
    max_value=10.0,
    value=1.0,
    step=0.1,
    format="%.1f",
)

# ========= Predict Button =========
if st.button("Predict Button"):
    try:
        X = np.array([[hours]])
        prediction = model.predict(X)
        predicted_marks = float(prediction[0])
        st.success(f"Predicted Marks : {predicted_marks:.1f}")
        st.balloons()
    except Exception as e:
        st.error(f"Prediction failed : {e}")
