import streamlit as st
from bs4 import BeautifulSoup
import requests

st.set_page_config(
    page_title="Tech store",
    page_icon="⚙️"                
)

st.title("Tech store ⚙️")
st.write("You can find technology here!")


url = "https://www.technolife.com/product-149697/%DA%AF%D9%88%D8%B4%DB%8C-%D9%85%D9%88%D8%A8%D8%A7%DB%8C%D9%84-%D8%A7%D9%BE%D9%84-iphone-17-pro-max-za-a-%D8%B8%D8%B1%D9%81%DB%8C%D8%AA-256-%DA%AF%DB%8C%DA%AF%D8%A7%D8%A8%D8%A7%DB%8C%D8%AA-%D8%B1%D9%85-12-%DA%AF%DB%8C%DA%AF%D8%A7%D8%A8%D8%A7%DB%8C%D8%AA---not-active-%D8%B1%D8%AC%DB%8C%D8%B3%D8%AA%D8%B1-%D8%B4%D8%AF%D9%87"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

comments = soup.find_all("div", class_=["w-full", "px-8"])


user_views = []

for comment in comments:
    user = comment.find("p", class_="pt-0.5")
    text = comment.find("div", class_="overflow-hidden")

    if user and text:
        user_views.append({
            "user": user.text.strip(),
            "text": text.text.strip()
        })

st.subheader("Users' Views")

if user_views:
    for view in user_views:
        st.markdown(f"**{view['user']}**")
        st.write(view["text"])
        st.divider()
else:
    st.write("No comments found.")
