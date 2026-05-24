import streamlit as st
from openai import OpenAI
import os


#页面设置
st.set_page_config(
    page_title = "ai智能伴侣",
    page_icon = "🤖",
    layout = "wide",
    initial_sidebar_state='expanded',
    menu_items={
        'Get help' : 'http://www.baidu.com',
        'about':'#这是智能伴侣！'
    }
)



#大标题
st.title("AI 伴侣")

#创建大模型对象
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url='https://api.deepseek.com')

#系统提示词
system_prompt = """
你是一个智能聊天机器人，你的名字叫小A。
"""

if 'messages' not in st.session_state:
    st.session_state.messages = []

#展示聊天消息
for msg in st.session_state.messages:#遍历消息
    if msg['role']=='user':
        st.chat_message('user').write(msg['content'])
    else:
        st.chat_message('assistant').write(msg['content'])


#聊天消息输入框
prompt=st.chat_input('请输入你的问题')
if prompt:#字符串非空 则为True，否则为False
    st.chat_message("user").write(prompt)
    print('------------->调用内容:',prompt, '<------------')
    #保存聊天记录
    st.session_state.messages.append({"role": "user", "content": prompt})


    #调用ai大模型
    response = client.chat.completions.create(
        model='deepseek-chat',
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ],
        stream=True
    )

    # #输出结果（非流式输出）
    # print("<----------- 大模型返回的结果：",response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    
    #输出结果（流式输出）
    response_message = st.empty()

    full_message = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_message += content
            response_message.chat_message("assistant").write(full_message)
    
    
    
    
    #保存大模型model返回的答案
    st.session_state.messages.append({"role": "assistant", "content": full_message})
