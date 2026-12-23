
import streamlit as st
import pandas as pd
import json

st.set_page_config(
    page_title="LaunchPad | GTM Intelligence",
    page_icon="🚀",
    layout="wide"
)

# ---------- HEADER ----------
st.title("🚀 LaunchPad")
st.subheader("B2B SaaS Go-to-Market Intelligence Platform")

st.write(
    "Define your ideal customers and build a structured "
    "foundation for smarter go-to-market decisions."
)

st.divider()

# ---------- SIDEBAR ----------
st.sidebar.title("LaunchPad")
st.sidebar.caption("GTM Intelligence Workspace")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "ICP Builder"]
)

# ---------- OVERVIEW ----------
if page == "Overview":

    st.header("Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Target Profiles", "0")
    col2.metric("Prospects Analysed", "0")
    col3.metric("GTM Opportunities", "0")

    st.info(
        "Welcome to LaunchPad! Start by creating your "
        "Ideal Customer Profile in the ICP Builder."
    )

    st.subheader("Your GTM Workflow")

    st.write("1. Define your Ideal Customer Profile.")
    st.write("2. Identify and score potential prospects.")
    st.write("3. Analyse your competitors.")
    st.write("4. Evaluate your sales funnel.")
    st.write("5. Develop a data-driven growth strategy.")

# ---------- ICP BUILDER ----------
elif page == "ICP Builder":

    st.header("🎯 Ideal Customer Profile Builder")

    st.write(
        "Describe the type of company most likely to benefit "
        "from your product or service."
    )

    with st.form("icp_form"):

        st.subheader("1. Company Information")

        company_name = st.text_input(
            "Your SaaS Company / Product Name"
        )

        industry = st.selectbox(
            "Target Industry",
            [
                "SaaS / Technology",
                "Financial Services",
                "Healthcare",
                "Education",
                "Retail / E-commerce",
                "Manufacturing",
                "Marketing & Advertising",
                "Other"
            ]
        )

        company_size = st.selectbox(
            "Target Company Size",
            [
                "1–10 employees",
                "11–50 employees",
                "51–200 employees",
                "201–500 employees",
                "501–1000 employees",
                "1000+ employees"
            ]
        )

        geography = st.text_input(
            "Target Geography",
            placeholder="e.g. India, United States, Europe"
        )

        st.divider()
        st.subheader("2. Buyer Persona")

        buyer_role = st.multiselect(
            "Target Decision Makers",
            [
                "Founder / CEO",
                "Chief Technology Officer",
                "Chief Marketing Officer",
                "Sales Director",
                "Product Manager",
                "Operations Manager",
                "Human Resources Manager"
            ]
        )

        st.divider()
        st.subheader("3. Customer Needs")

        pain_points = st.multiselect(
            "What problems does your product solve?",
            [
                "High customer acquisition cost",
                "Low sales conversion",
                "Poor customer retention",
                "Manual business processes",
                "Limited market visibility",
                "Inefficient team collaboration",
                "Lack of data-driven decisions"
            ]
        )

        budget = st.selectbox(
            "Expected Customer Budget",
            [
                "Under ₹10,000/month",
                "₹10,000–₹50,000/month",
                "₹50,000–₹1 lakh/month",
                "₹1–5 lakh/month",
                "Above ₹5 lakh/month",
                "Not yet determined"
            ]
        )

        urgency = st.selectbox(
            "How urgent is the problem?",
            [
                "High — immediate need",
                "Medium — planning to solve",
                "Low — exploring options"
            ]
        )

        submitted = st.form_submit_button(
            "Generate Ideal Customer Profile",
            use_container_width=True
        )

    if submitted:

        profile = {
            "company_product": company_name,
            "target_industry": industry,
            "company_size": company_size,
            "geography": geography,
            "buyer_personas": buyer_role,
            "pain_points": pain_points,
            "expected_budget": budget,
            "problem_urgency": urgency
        }

        st.session_state["icp_profile"] = profile

        st.success("Your Ideal Customer Profile has been created!")

    # ---------- DISPLAY PROFILE ----------
    if "icp_profile" in st.session_state:

        profile = st.session_state["icp_profile"]

        st.divider()
        st.subheader("Your Generated ICP")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Company Information**")
            st.write("Product:", profile["company_product"] or "Not provided")
            st.write("Industry:", profile["target_industry"])
            st.write("Company Size:", profile["company_size"])
            st.write("Geography:", profile["geography"] or "Not provided")

        with col2:
            st.markdown("**Buyer & Customer Needs**")
            st.write("Decision Makers:", ", ".join(profile["buyer_personas"]) or "Not specified")
            st.write("Pain Points:", ", ".join(profile["pain_points"]) or "Not specified")
            st.write("Budget:", profile["expected_budget"])
            st.write("Urgency:", profile["problem_urgency"])

        st.download_button(
            label="Download ICP Profile (JSON)",
            data=json.dumps(profile, indent=4),
            file_name="launchpad_icp_profile.json",
            mime="application/json"
        )
