import streamlit as st
from openai import OpenAI
import os
import json
from datetime import datetime


# 保存会话的函数
def save_session():
     if st.session_state.curren_session:
            #构建新的会话对象
            session_data = {
                "nick_name":st.session_state.nick_name,
                "nick_character":st.session_state.nick_character,
                'curren_session':st.session_state.curren_session,
                "messages":st.session_state.messages
            }

            #如果sessions 文件夹不存在，则创建
            if not os.path.exists('sessions'):
                os.mkdir('sessions')
            
            #保存会话数据
            with open(f'sessions/{st.session_state.curren_session}.json','w',encoding='utf-8') as f:
                json.dump(session_data,f,ensure_ascii=False,indent=2)
#生成会话标识的函数
def generate_session_name():
    return datetime.now().strftime('%Y-%m-%d_%H-%M-%S')

#加载会话的函数
def load_sessions():
    session_list = []
    #遍历sessions文件夹
    if os.path.exists('sessions'):
        files_list = os.listdir('sessions')
        for filename in files_list:
            if filename.endswith('.json'):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

#加载制定的会话的函数
def load_session(session):
    try:
        if os.path.exists(f'sessions/{session}.json'):
            #读取会话数据
            with open(f'sessions/{session}.json','r',encoding='utf-8') as f:
                session_data=json.load(f)
                st.session_state.messages = session_data['messages']
                st.session_state.nick_name = session_data['nick_name']
                st.session_state.nick_character = session_data['nick_character']
                st.session_state.curren_session = session
    except Exception:
        st.error('加载会话失败！')

#删除会话的函数
def delete_session(session):
    try:
        if os.path.exists(f'sessions/{session}.json'):
           os.remove(f'sessions/{session}.json')
            #如果删除的是当前会话，则需要更新信息列表
        if session == st.session_state.curren_session:
            st.session_state.messages = []
            st.session_state.curren_session = generate_session_name()
    except Exception:
        st.error('删除会话失败！') 




#初始化消息列表
if 'messages' not in st.session_state:
    st.session_state.messages = []
#初始化昵称
if 'nick_name' not in st.session_state:
    st.session_state.nick_name = 'chovy'
#初始化性格
if 'nick_character' not in st.session_state:
    st.session_state.nick_character = '温顺体贴的南方姑娘'
#对话标识
if 'curren_session' not in st.session_state:
    #datetime表示获取时间 strftime()来格式化
    st.session_state.curren_session = generate_session_name()

#页面设置
st.set_page_config(
    page_title = "ai智能伴侣",
    page_icon = "🤖",
    layout = "wide",
    initial_sidebar_state='auto',
    menu_items={
        'Get help' : 'http://www.baidu.com',
        'about':'#这是智能伴侣！'
    }
)

#大标题
st.title("这是一个大标题")

#创建大模型对象
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url='https://api.deepseek.com')

#系统提示词
system_prompt = """
你叫%s，现在是用户的真实好友，请完全代入好友角色。：
规则：
1. 每次只回1条消息
2. 禁止任何场景或状态描述性文字
3. 匹配用户的语言
4. 回复简短，像微信聊天一样
5. 有需要的话可以用😊等emoji表情
6. 用符合好友性格的方式对话
7. 回复的内容，要充分体现好友的性格特征
好友性格：
    - %s
你必须严格遵守上述规则来回复用户。
"""

#展示聊天消息
st.text(f'当前会话：%s' % st.session_state.curren_session)
for msg in st.session_state.messages:#遍历消息
    if msg['role']=='user':
        st.chat_message('user').write(msg['content'])
    else:
        st.chat_message('assistant').write(msg['content'])


#聊天消息输入框
prompt=st.chat_input('请输入你的问题')
if prompt:#字符串非空 则为True，否则为False
    st.chat_message("user").write(prompt)
    print('------------->用户信息:',prompt)
    #保存聊天记录
    st.session_state.messages.append({"role": "user", "content": prompt})


    #调用ai大模型
    response = client.chat.completions.create(
        model='deepseek-chat',
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.nick_name,st.session_state.nick_character)},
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
    
    #保存会话信息
    save_session()



#制作一个侧边栏

#侧边栏新建会话
with st.sidebar:
    st.subheader("ai控制面板")
    if st.button('新建会话',width='stretch'):
        
        #保存当前会话
        save_session()
        
        #创建新的会话
        if st.session_state.messages:#如果有消息，那么创建新的会话
            st.session_state.messages = []
            st.session_state.curren_session = generate_session_name()
            save_session()
            st.rerun()

    #侧边栏历史会话列表
    st.text("历史会话列表")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            #三元运算符：如果变量为真，则返回第一个值，否则返回第二个表达式的值-->语法1 if else 语法2
            # type='primary' if session == st.session_state.curren_session else 'secondary'
            if st.button(session,width='stretch',type='primary' if session == st.session_state.curren_session else 'secondary'):
                load_session(session)
                st.rerun()
        with col2:
            if st.button('',icon='✖',width='stretch',key=session):
                delete_session(session)
                st.rerun()
    #分割线
    st.divider()



    st.subheader("ai角色")
    nick_name=st.text_input("角色姓名：",placeholder="请输入角色的姓名",value= st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    nick_character=st.text_area("角色性格：",placeholder="请输入角色性格",value= st.session_state.nick_character)
    if nick_character:
        st.session_state.nick_character = nick_character



