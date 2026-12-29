
import os
import requests
import streamlit as st

# Backend API URL
API = st.secrets.get(
    "API_URL",
    os.getenv(
        "API_URL",
        "https://project-1-eztw.onrender.com"
    )
).rstrip("/")

st.set_page_config(page_title="Telco Customer Churn")

st.title("Telco Customer Churn Prediction")

with st.form("predict"):

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        value=2
    )

    monthly = st.number_input(
        "Monthly charges",
        min_value=0.0,
        value=70.5
    )

    total = st.number_input(
        "Total charges",
        min_value=0.0,
        value=141.0
    )

    missing_total = st.checkbox("Total charges unavailable")

    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    submitted = st.form_submit_button("Predict")

if submitted:

    st.session_state.pop("prediction", None)

    try:
        with st.spinner("Predicting..."):

            payload = {
                "tenure": tenure,
                "MonthlyCharges": monthly,
                "TotalCharges": None if missing_total else total,
                "Contract": contract
            }

            response = requests.post(
                f"{API}/predict",
                json=payload,
                timeout=60
            )

            # Show actual backend errors
            if response.status_code != 200:
                st.error(f"Backend error: HTTP {response.status_code}")
                st.code(response.text)
                st.stop()

            result = response.json()

            # Verify response fields
            if "churn_probability" not in result or "prediction" not in result:
                st.error("Backend returned an unexpected response:")
                st.json(result)
                st.stop()

            st.session_state["prediction"] = result

    except requests.exceptions.ConnectionError as e:
        st.error("Cannot connect to Render backend.")
        st.code(str(e))

    except requests.exceptions.Timeout:
        st.error("Backend request timed out. Please try again.")

    except requests.exceptions.RequestException as e:
        st.error("Request failed.")
        st.code(str(e))

    except ValueError as e:
        st.error("Backend did not return valid JSON.")
        st.code(str(e))

if "prediction" in st.session_state:

    result = st.session_state["prediction"]

    st.subheader("Prediction Results")

    st.metric(
        "Estimated churn probability",
        f"{float(result['churn_probability']):.1%}"
    )

    st.write("Predicted churn:", result["prediction"])

    st.caption(
        "Classroom model. Use actual outcomes to evaluate predictions."
    )
