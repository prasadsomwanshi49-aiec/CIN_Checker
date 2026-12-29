
import streamlit as st
import re
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="CIN Checker",
    page_icon="🏢",
    layout="centered"
)

# State codes
STATE_CODES = {
    "AN": "Andaman and Nicobar Islands",
    "AP": "Andhra Pradesh",
    "AR": "Arunachal Pradesh",
    "AS": "Assam",
    "BR": "Bihar",
    "CH": "Chandigarh",
    "CG": "Chhattisgarh",
    "DL": "Delhi",
    "GA": "Goa",
    "GJ": "Gujarat",
    "HR": "Haryana",
    "HP": "Himachal Pradesh",
    "JK": "Jammu and Kashmir",
    "JH": "Jharkhand",
    "KA": "Karnataka",
    "KL": "Kerala",
    "LA": "Ladakh",
    "LD": "Lakshadweep",
    "MP": "Madhya Pradesh",
    "MH": "Maharashtra",
    "MN": "Manipur",
    "ML": "Meghalaya",
    "MZ": "Mizoram",
    "NL": "Nagaland",
    "OD": "Odisha",
    "PY": "Puducherry",
    "PB": "Punjab",
    "RJ": "Rajasthan",
    "SK": "Sikkim",
    "TN": "Tamil Nadu",
    "TS": "Telangana",
    "TR": "Tripura",
    "UP": "Uttar Pradesh",
    "UK": "Uttarakhand",
    "WB": "West Bengal"
}

# Common company type codes
COMPANY_TYPES = {
    "PTC": "Private Limited Company",
    "PLC": "Public Limited Company",
    "OPC": "One Person Company",
    "GOI": "Government of India Company",
    "SGC": "State Government Company",
    "FLC": "Foreign Public Company",
    "FTC": "Foreign Private Company",
    "NPL": "Section 8 / Non-profit Company",
    "GAP": "Guarantee and Association Public",
    "GAT": "Guarantee and Association Private",
    "ULL": "Unlimited Liability Public",
    "ULT": "Unlimited Liability Private"
}

def check_cin(cin):

    cin = cin.strip().upper()

    # Check length and format
    pattern = r"^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$"

    if not re.fullmatch(pattern, cin):
        return False, "Invalid CIN format", None

    # Extract information
    listing = cin[0]
    industry = cin[1:6]
    state = cin[6:8]
    year = int(cin[8:12])
    company_type = cin[12:15]
    registration = cin[15:21]

    # Validate state
    if state not in STATE_CODES:
        return False, "Invalid state code", None

    # Validate year
    if year < 1850 or year > datetime.now().year:
        return False, "Invalid incorporation year", None

    # Validate company type
    if company_type not in COMPANY_TYPES:
        return False, "Unknown company type code", None

    details = {
        "Listing Status": (
            "Listed" if listing == "L" else "Unlisted"
        ),
        "Industry Code": industry,
        "State": STATE_CODES[state],
        "Incorporation Year": year,
        "Company Type": COMPANY_TYPES[company_type],
        "Registration Number": registration
    }

    return True, "CIN format is valid!", details


# Application interface
st.title("🏢 CIN Checker")
st.write(
    "Corporate Identification Number Validation System"
)

st.divider()

cin_input = st.text_input(
    "Enter Company CIN",
    placeholder="Example: U72900MH2020PTC123456"
)

if st.button("Check CIN", type="primary"):

    if not cin_input.strip():
        st.warning("Please enter a CIN number.")

    else:
        valid, message, details = check_cin(cin_input)

        if valid:
            st.success(message)

            st.subheader("Company CIN Details")

            st.write("**Entered CIN:**", cin_input.upper())

            for key, value in details.items():
                st.write(f"**{key}:** {value}")

        else:
            st.error(message)

st.divider()

st.caption(
    "Note: This application validates CIN structure and "
    "selected fields. It does not confirm actual registration "
    "or active company status with MCA."
)
