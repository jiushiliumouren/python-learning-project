import streamlit as st

#页面设置
st.set_page_config(
    page_title = "元神启动",
    page_icon = "😀",
    layout = "wide",
    initial_sidebar_state='expanded',
    menu_items={
        'Get help' : 'http://www.baidu.com',
        'about':'#这是原神启动器！'
    }
)

