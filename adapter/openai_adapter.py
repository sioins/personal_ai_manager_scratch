from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType, create_openai_functions_agent, AgentExecutor

from services.memory.memory_manager import MemoryManager
from services.tools.base_tools import get_all_tools


class OpenAIModelChatAdapter:
    """负责处理openai的api"""

    def __init__(self, api_key: str, model_name: str, base_url: str):
        self.model_name = model_name
        self.tools = get_all_tools()
        self.memory_manager = MemoryManager()
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",  # important
            return_messages=True
        )
        self.memory = self.memory_manager.memory  # ConversationBufferMemory实例，类型是 ConversationBufferMemory类型

        self.llm = ChatOpenAI(
            api_key=api_key,
            model=model_name,
            base_url=base_url,
            temperature=0
        )
        # self.agent = initialize_agent(
        #     tools=self.tools,
        #     llm=self.llm,
        #     agent=AgentType.OPENAI_FUNCTIONS,
        #     verbose=True,
        #     memory=self.memory_manager.memory
        # )

        prompt = ChatPromptTemplate.from_messages([
            ("system", "你是一个严谨的AI助手。"),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}")
        ])

        self.chain = prompt | self.llm

    def chat(self, user_input):
        history = self.memory_manager.load().get("chat_history")

        response = self.chain.invoke({
            "input": user_input,
            "chat_history": history
        })

        self.memory_manager.save(
            input_text=user_input,
            output_text=response.content
        )

        return response.content

    def chat_with_tool(self, user_input: str):
        """
        调用 Agent 进行对话
        - user_input: 当前用户输入
        - Agent 会自动使用 Memory 拼接上下文
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", "你是一个严谨的AI助手。"),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder("agent_scratchpad"),  # 工具推理轨迹
        ])
        agent = create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )  # 返回一个runnable对象，不是Chain对象，不能用run，常用invoke
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True
        )
        # memory type: <class 'langchain.memory.buffer.ConversationBufferMemory'>
        # memory_manager type: <class 'services.memory.memory_manager.MemoryManager'>
        print("memory type:", type(self.memory))
        print("memory_manager type:", type(self.memory_manager))
        return agent_executor.invoke({"input": user_input})  # 不能用run




