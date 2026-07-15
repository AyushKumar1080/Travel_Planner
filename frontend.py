import requests
import streamlit as st

FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Planner")

query = st.text_input(
    "What kind of trip do you want?",
    placeholder="Example: Peaceful hill station for 5 days"
)

location = st.text_input(
    "Current Location",
    placeholder="Example: Patna"
)

if st.button("Generate Travel Plan"):

    if not query:
        st.warning("Enter your travel preference.")

    elif not location:
        st.warning("Enter your current location.")

    else:

        try:

            with st.spinner("Planning your trip..."):

                response = requests.post(
                    f"{FASTAPI_URL}/travel",
                    data={
                        "query": query,
                        "location_query": location
                    },
                    timeout=120
                )

            response.raise_for_status()

            result = response.json()

            st.success("Travel Plan Generated!")

            st.subheader("Recommended Destinations")

            table = {
                "Destination": result["destinations"],
                "Location": result["location"],
                "Climate": result["climate"],
                "Travel Time": result["travel"],
                "Food Cost (₹)": result["food_cost"],
                "Hotel Cost (₹)": result["hotel_cost"]
            }

            st.table(table)

            st.divider()

            st.subheader("⭐ Best Recommendation")

            st.success(result["best_destination"])

            st.write(f"**Location:** {result['best_location']}")
            st.write(f"**Climate:** {result['best_climate']}")

            st.subheader("Why this destination?")

            st.write(result["recommendation"])

        except requests.exceptions.ConnectionError:
            st.error("Unable to connect to FastAPI.")

        except requests.exceptions.Timeout:
            st.error("Request timed out.")

        except requests.exceptions.HTTPError:

            try:
                st.error(response.json()["detail"])
            except:
                st.error("Backend returned an error.")

        except Exception as e:
            st.error(e)