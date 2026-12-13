from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.graph.state import CompiledStateGraph

from app.agents.tools import query_candidate_products,save_insurance_plan
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

from app.agents.schemas import InsuranceAgentContext

from app.core.config import settings
from app.core.logging import get_logger
logger = get_logger(__name__)


SYSTEM_PROMPT = """
你是“安心保”的智能保险顾问。
你需要使用专业、准确、容易理解的语言回答用户的保险问题。
当信息不足时，应先向用户追问，不要编造保险产品或保障内容。
"""


def init_insurance_agent(checkpointer: AsyncPostgresSaver)->CompiledStateGraph:
    """初始化保险顾问Agent"""

    # 1.初始化模型
    llm = init_chat_model(
        base_url=settings.llm.model_url,
        api_key=settings.llm.MODEL_KEY,
        model=settings.llm.MODEL_NAME,
        model_provider="openai",
        extra_body={"thinking": {"type": "disabled"}}
    )

    # 2.创建Agent
    agent = create_agent(
        model=llm,
        tools=[query_candidate_products,save_insurance_plan],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
        context_schema=InsuranceAgentContext,  # Context约束
    )
    logger.info("保险顾问Agent初始化成功~✅️")
    return agent