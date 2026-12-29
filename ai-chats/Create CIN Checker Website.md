# Create CIN Checker Website

## You

Create a simple CIN Checker website using Python and Streamlit. It should allow users to enter a CIN number and check whether its format is valid or invalid. If valid, display the company state, industry code, incorporation year, company type and listing status. Add a simple design and proper error messages. Make the code easy to understand and run in VS Code.

## ChatGPT

Here is a simple, beginner-friendly **CIN Checker Website** using Python and Streamlit. It is suitable for a college project and can be developed and run directly in VS Code.

The website will check the CIN format and display company details based on the CIN structure.

## 1. Project features

- Enter a 21-character CIN number.
- Check whether the CIN format is valid or invalid.
- Display company state.
- Display industry code.
- Display incorporation year.
- Display company type.
- Display listing status.
- Show proper error messages.
- Simple and clean website design.

## 2. Project folder structure

Create a folder named `CIN_Checker` in VS Code.

```text
CIN_Checker/
│
├── app.py
└── requirements.txt
```

## 3. Install required libraries

Open the VS Code terminal and execute:

```bash
pip install streamlit
```

Create `requirements.txt` and add:

```text
streamlit
```

## 4. Main Python code

Create a file named `app.py` and paste this code.

<CodeBlock language="python" editable>
import streamlit as st
import re

# Page configuration
st.set_page_config(
    page_title="CIN Checker",
    page_icon="🏢",
    layout="centered"
)

# Indian state codes
states = {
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
    "MH": "Maharashtra",
    "ML": "Meghalaya",
    "MN": "Manipur",
    "MP": "Madhya Pradesh",
    "MZ": "Mizoram",
    "NL": "Nagaland",
    "OD": "Odisha",
    "PB": "Punjab",
    "PY": "Puducherry",
    "RJ": "Rajasthan",
    "SK": "Sikkim",
    "TN": "Tamil Nadu",
    "TR": "Tripura",
    "TS": "Telangana",
    "UK": "Uttarakhand",
    "UP": "Uttar Pradesh",
    "WB": "West Bengal"
}

# Website heading
st.title("🏢 CIN Checker")
st.write("Check the format of an Indian Company Identification Number.")

st.divider()

# User input
cin = st.text_input(
    "Enter your CIN Number",
    placeholder="Example: U12345MH2020PTC123456"
).strip().upper()

# Check button
if st.button("Check CIN", use_container_width=True):

    if not cin:
        st.error("Please enter a CIN number.")

    elif len(cin) != 21:
        st.error("Invalid CIN! CIN must contain exactly 21 characters.")

    else:

        # CIN format pattern
        pattern = r"^[UL]\d{5}[A-Z]{2}\d{4}[A-Z]{3}\d{6}$"

        if not re.match(pattern, cin):
            st.error("Invalid CIN format. Please enter a correct CIN.")

        elif cin[6:8] not in states:
            st.error("Invalid state code in CIN.")

        elif int(cin[8:12]) > 2026 or int(cin[8:12]) < 1857:
            st.error("Invalid incorporation year.")

        else:
            st.success("Valid CIN Format!")

            # Extract company details
            listing_code = cin[0]
            industry_code = cin[1:6]
            state_code = cin[6:8]
            year = cin[8:12]
            company_type = cin[12:15]

            # Listing status
            if listing_code == "L":
                listing_status = "Listed"
            else:
                listing_status = "Unlisted"

            # Company type
            company_types = {
                "PTC": "Private Limited Company",
                "PLC": "Public Limited Company",
                "OPC": "One Person Company",
                "FTC": "Foreign Company"
            }

            company_name = company_types.get(
                company_type,
                "Other / Unclassified Company Type"
            )

            st.subheader("Company Details")

            st.write("**State:**", states[state_code])
            st.write("**Industry Code:**", industry_code)
            st.write("**Incorporation Year:**", year)
            st.write("**Company Type:**", company_name)
            st.write("**Listing Status:**", listing_status)

st.divider()

st.caption("CIN Checker | Student Project | Python + Streamlit")
</CodeBlock>

**Important:** This project checks the CIN's structure and extracts information encoded in it. It does not verify that the CIN is actually registered with the Ministry of Corporate Affairs (MCA). The industry code is the five-digit activity code, not a verified industry description. Also, the company type codes are simplified examples; the format check does not establish that a company exists.

## 5. Run the project in VS Code

Open the terminal inside your `CIN_Checker` folder.

Execute:

```bash
python -m streamlit run app.py
```

Your website will automatically open in your browser.

<AsyncImageGroup query={["simple modern Streamlit dashboard web app clean centered input validation interface","Streamlit minimal business lookup dashboard UI green success message"]} aspectRatio="16:9" layout="carousel"/>

## 6. Example CIN for testing

You can use this example to test the format:

```text
U12345MH2020PTC123456
```

Expected output:

| Field | Result |
|---|---|
| CIN Status | Valid format |
| State | Maharashtra |
| Industry Code | 12345 |
| Incorporation Year | 2020 |
| Company Type | Private Limited Company |
| Listing Status | Unlisted |

This is a synthetic example for testing, not a verified registered company.

## 7. How the project works

1. User enters a CIN number.
2. Python receives the CIN.
3. The program checks whether it contains 21 characters.
4. Regular expressions check the CIN structure.
5. Python extracts the information from different positions.
6. Streamlit displays the results.

**Technologies used:**
- Python – Main programming language.
- Streamlit – Website development.
- Regex – CIN format validation.

## 8. Next step: Run and test

Once the website runs successfully, you can improve it by adding a more attractive student-project design, a clear/reset button, and actual MCA company verification through an authorized data source.
