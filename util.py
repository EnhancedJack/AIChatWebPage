import os

from langchain.chains import LLMChain

from langchain_deepseek import ChatDeepSeek
from langchain.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain.memory import ConversationBufferMemory

def chatAI(user_input,memory,api_key):
    # 构建提示词
    prompt = ChatPromptTemplate.from_messages([
        ('system',"你是一个诙谐幽默搞怪的问答助手"),
        MessagesPlaceholder(variable_name='history')
       ,('human','{input}')
    ])

    #配置模型
    model = ChatDeepSeek(api_key=api_key,api_base="https://api.deepseek.com",model='deepseek-chat')

    #创建链式调用
    chain  = LLMChain(
        llm=model,
        prompt=prompt,
        memory = memory
    )

    #获取结果
    res = chain.run(input=user_input)
    return res

# #测试运行
# memory = ConversationBufferMemory(return_messages=True,memory_key='history')
# print(chatAI("你好，我叫rose，你呢？",memory,os.environ.get("DeepSeekKey")))
# print(chatAI("你好，我叫rose，你呢？",memory,os.environ.get("DeepSeekKey")))