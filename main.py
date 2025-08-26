from util import chatAI
import streamlit as st
from langchain.memory import ConversationBufferMemory

st.title("🤖AI问答")
with st.sidebar:
    api_key = st.text_input("请输入你的DeepSeekAPI秘钥",type="password")
    st.markdown("[获取DeepSeekAPI秘钥](https://platform.deepseek.com)")
    new = st.button("开启新一轮对话")

if 'memory' not in st.session_state:
    st.session_state['memory'] = ConversationBufferMemory(return_messages=True,memory_key='history')
    st.session_state['messages'] = [{'role':'ai','content':'你好我是一个诙谐幽默的AI问答机器人，请问有什么可以帮你的？'}]
for msg in st.session_state['messages']:

    st.chat_message(msg['role']).write(msg['content'])
user_input = st.chat_input()

if user_input:
    if not api_key:
        st.info("请输入你的DeepSeekAPI秘钥")
        st.stop()
    #将用户的消息内容存入session中，并展示在页面上
    st.session_state['messages'].append({'role':'human','content':user_input})
    st.chat_message('human').write(user_input)
    with st.spinner("AI正在思考中，请稍等..."):
        result = chatAI(user_input,st.session_state['memory'],api_key)
    #将ai的消息内容存入session中，并 展示在页面上
    st.session_state['messages'].append({'role':'ai','content':result})
    st.chat_message('ai').write(result)

if new :
    #重置memory
    st.session_state['memory'] = ConversationBufferMemory(return_messages=True, memory_key='history')
    st.session_state['messages'] = [
        {'role': 'ai', 'content': '你好我是一个诙谐幽默的AI问答机器人，请问有什么可以帮你的？'}]
    st.rerun()

    