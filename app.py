import streamlit as st
import pandas as pd
from scraper import fetch_instagram_data

st.set_page_config(
    page_title="Instagram Post Scraper",
    page_icon="📊"
)

st.title("📊 Instagram Post Scraper")

profile_url = st.text_input(
    "Instagram Profile URL"
)

days_limit = st.number_input(
    "Number of Days",
    min_value=1,
    value=30
)

if st.button("Generate Report"):

    if not profile_url:
        st.error("Please enter an Instagram profile URL")

    else:

        with st.spinner("Fetching Instagram posts..."):

            data = fetch_instagram_data(
                profile_url,
                days_limit
            )

            if len(data) == 0:

                st.warning("No posts found")

            else:

                df = pd.DataFrame(data)

                excel_file = "instagram_report.xlsx"

                df.to_excel(
                    excel_file,
                    index=False
                )

                st.success(
                    f"{len(df)} posts found"
                )

                with open(
                    excel_file,
                    "rb"
                ) as file:

                    st.download_button(
                        label="⬇ Download Excel Report",
                        data=file,
                        file_name="instagram_report.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )