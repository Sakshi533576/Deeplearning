import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="UP Govt Smart Portal", page_icon="🏛️", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #e0f7fa, #f1f8ff);
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #003366;
}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 3px 3px 12px rgba(0,0,0,0.15);
    margin-bottom: 15px;
}
.stButton>button {
    background-color: #0059b3;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 50px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<p class="title">🏛️ UP Government Smart Schemes Portal</p>', unsafe_allow_html=True)

# ---------------- IMAGE ----------------
st.image("https://upload.wikimedia.org/wikipedia/commons/4/4c/Uttar_Pradesh_map.png",
         caption="Uttar Pradesh Map", use_container_width=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to", ["Home", "Eligibility Checker", "Documents", "AI Assistant"])

# ---------------- SCHEME DATA ----------------
schemes = {
    "Kanya Sumangala": {
        "desc": "Financial support for girl child",
        "link": "https://mksy.up.gov.in",
        "docs": ["Aadhaar", "Birth Certificate", "Income Certificate", "Bank Passbook"]
    },
    "PM Kisan": {
        "desc": "₹6000/year for farmers",
        "link": "https://pmkisan.gov.in",
        "docs": ["Aadhaar", "Land Records", "Bank Account"]
    },
    "Free Tablet Yojana": {
        "desc": "Free tablet for students",
        "link": "https://up.gov.in",
        "docs": ["Aadhaar", "College ID", "Marksheet"]
    },
    "Vridha Pension": {
        "desc": "Monthly pension for elderly",
        "link": "https://sspy-up.gov.in",
        "docs": ["Aadhaar", "Age Proof", "Income Certificate"]
    },
    "PM Awas": {
        "desc": "Housing for poor families",
        "link": "https://pmaymis.gov.in",
        "docs": ["Aadhaar", "Income Certificate", "Residence Proof"]
    },
    "Ration Card": {
        "desc": "Subsidized food grains",
        "link": "https://fcs.up.gov.in",
        "docs": ["Aadhaar", "Income Certificate", "Family Details"]
    }
}

# Icons
icons = {
    "Kanya Sumangala": "👧",
    "PM Kisan": "🚜",
    "Free Tablet Yojana": "📱",
    "Vridha Pension": "👴",
    "PM Awas": "🏠",
    "Ration Card": "🍚"
}

# ---------------- HOME ----------------
if page == "Home":
    st.header("🏠 Welcome 👋")
    st.write("Click on any scheme below to get details 👇")

    search = st.text_input("🔍 Search Scheme")

    cols = st.columns(3)

    for i, (name, data) in enumerate(schemes.items()):
        if search.lower() in name.lower() if search else True:
            with cols[i % 3]:
                if st.button(f"{icons[name]} {name}"):
                    st.success(data["desc"])
                    st.markdown(f"[Apply Here]({data['link']})")

                    st.subheader("📑 Documents Required:")
                    for doc in data["docs"]:
                        st.write(f"✔️ {doc}")

# ---------------- ELIGIBILITY ----------------
elif page == "Eligibility Checker":
    st.header("✅ Check Your Eligibility")

    age = st.number_input("Age", 1, 100)
    income = st.number_input("Annual Income ₹", 0)
    profession = st.selectbox("Profession", ["Student", "Farmer", "Worker", "Other"])

    if st.button("Check Eligibility"):
        if profession == "Student":
            st.success("Eligible: Free Tablet & Scholarship")
        elif profession == "Farmer":
            st.success("Eligible: PM Kisan")
        elif age > 60:
            st.success("Eligible: Vridha Pension")
        elif income < 200000:
            st.success("Eligible: Ration Card & PM Awas")
        else:
            st.info("Check general schemes")

# ---------------- DOCUMENTS ----------------
elif page == "Documents":
    st.header("📑 Documents Required")

    scheme_select = st.selectbox("Select Scheme", list(schemes.keys()))

    st.subheader(f"Documents for {scheme_select}")
    for doc in schemes[scheme_select]["docs"]:
        st.write(f"✔️ {doc}")

# ---------------- AI ASSISTANT ----------------
elif page == "AI Assistant":
    st.header("🤖 AI Assistant")

    query = st.text_input("Ask your question")

    def ai_response(q):
        q = q.lower()
        if "farmer" in q:
            return "You should apply for PM Kisan 👉 https://pmkisan.gov.in"
        elif "student" in q:
            return "Free Tablet & Scholarship schemes available"
        elif "girl" in q:
            return "Kanya Sumangala is best option 👉 https://mksy.up.gov.in"
        elif "pension" in q:
            return "Vridha Pension 👉 https://sspy-up.gov.in"
        else:
            return "Visit official UP website 👉 https://up.gov.in"

    if st.button("Ask AI"):
        st.success(ai_response(query))  