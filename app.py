import streamlit as st
from google import genai

MODEL = "gemini-3.1-flash-lite"  # change this if Google retires the model

STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka",
    "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya",
    "Mizoram", "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim",
    "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand",
    "West Bengal", "Andaman and Nicobar Islands", "Chandigarh",
    "Dadra and Nagar Haveli and Daman and Diu", "Delhi", "Jammu and Kashmir",
    "Ladakh", "Lakshadweep", "Puducherry",
]

# State: {famous city: business it is known for}
CITIES = {
    "Andhra Pradesh": {"Guntur": "chilli trade", "Visakhapatnam": "port and steel", "Bhimavaram": "aquaculture"},
    "Arunachal Pradesh": {"Itanagar": "government services and trade", "Ziro": "tourism and farming"},
    "Assam": {"Guwahati": "trade and logistics", "Dibrugarh": "tea and oil"},
    "Bihar": {"Bhagalpur": "silk", "Muzaffarpur": "litchi"},
    "Chhattisgarh": {"Bhilai": "steel", "Raipur": "rice mills and trade"},
    "Goa": {"Panaji": "tourism", "Vasco da Gama": "port and shipping"},
    "Gujarat": {"Surat": "diamonds and textiles", "Morbi": "ceramic tiles"},
    "Haryana": {"Gurugram": "IT and services", "Panipat": "home textiles"},
    "Himachal Pradesh": {"Shimla": "tourism and apples", "Baddi": "medicine manufacturing"},
    "Jharkhand": {"Jamshedpur": "steel and vehicles", "Dhanbad": "coal"},
    "Karnataka": {"Bengaluru": "IT and startups", "Mysuru": "silk and tourism"},
    "Kerala": {"Kochi": "port, tourism and spices", "Kozhikode": "spice trade"},
    "Madhya Pradesh": {"Indore": "trade and food products", "Chanderi": "handloom sarees"},
    "Maharashtra": {"Mumbai": "finance and films", "Pune": "vehicles and IT", "Nashik": "grapes and onions"},
    "Manipur": {"Imphal": "handloom and handicrafts"},
    "Meghalaya": {"Shillong": "tourism and education"},
    "Mizoram": {"Aizawl": "handloom and bamboo"},
    "Nagaland": {"Dimapur": "trade", "Kohima": "tourism and handicrafts"},
    "Odisha": {"Cuttack": "silver filigree", "Rourkela": "steel"},
    "Punjab": {"Ludhiana": "hosiery and bicycles", "Jalandhar": "sports goods"},
    "Rajasthan": {"Jaipur": "gems, jewellery and tourism", "Kota": "exam coaching"},
    "Sikkim": {"Gangtok": "tourism and organic farming"},
    "Tamil Nadu": {"Tiruppur": "knitwear", "Coimbatore": "pumps and textile machinery", "Sivakasi": "printing and fireworks"},
    "Telangana": {"Hyderabad": "IT and pharma", "Warangal": "cotton and textiles"},
    "Tripura": {"Agartala": "bamboo crafts"},
    "Uttar Pradesh": {"Kanpur": "leather", "Moradabad": "brassware", "Agra": "footwear and tourism"},
    "Uttarakhand": {"Haridwar": "pilgrimage and manufacturing", "Dehradun": "education and tourism"},
    "West Bengal": {"Kolkata": "trade and services", "Siliguri": "tea and transport"},
    "Andaman and Nicobar Islands": {"Port Blair (Sri Vijaya Puram)": "tourism and fishing"},
    "Chandigarh": {"Chandigarh": "government and IT services"},
    "Dadra and Nagar Haveli and Daman and Diu": {"Silvassa": "manufacturing", "Daman": "industry and tourism"},
    "Delhi": {"New Delhi": "trade, services and tourism"},
    "Jammu and Kashmir": {"Srinagar": "handicrafts and tourism", "Jammu": "trade and pilgrimage travel"},
    "Ladakh": {"Leh": "tourism and apricots"},
    "Lakshadweep": {"Kavaratti": "fishing and coconut"},
    "Puducherry": {"Puducherry": "tourism"},
}

st.title("Startup idea finder")
st.write("Get ideas that fit you, then test them with real people.")

api_key = st.text_input("Gemini API key", type="password")
skills = st.text_input("Your skills", placeholder="basic Python, electronics")
interests = st.text_input("Your interests", placeholder="farming, health")
budget = st.number_input("Budget (₹)", min_value=0, value=5000, step=1000)
state = st.selectbox("Your state or union territory", STATES, index=None)
famous = CITIES.get(state, {})
choice = st.selectbox("City", list(famous) + ["Other"])
if choice == "Other":
    city = st.text_input("Your city, town or village")
    known_for = "not given"
else:
    city = choice
    known_for = famous[choice]

if st.button("Get ideas"):
    if not (api_key and skills and interests and state and city):
        st.warning("Please fill in all the boxes.")
    else:
        prompt = (
            f"Suggest 3 startup ideas for a student in {city}, {state}, India. "
            f"The area is known for: {known_for}. Skills: {skills}. "
            f"Interests: {interests}. Budget: Rs {budget}. "
            "For each idea give the problem, who would pay, the first cheap "
            "test, and the main risk. Use simple English."
        )
        try:
            client = genai.Client(api_key=api_key)
            with st.spinner("Thinking..."):
                reply = client.models.generate_content(model=MODEL, contents=prompt)
            st.write(reply.text)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
