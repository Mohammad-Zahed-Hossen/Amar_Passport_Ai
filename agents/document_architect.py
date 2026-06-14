from crewai import Agent
from utils.llm_config import gemini_llm


document_architect = Agent(
    role="Documentation Officer",

    goal="""
    Generate a customized passport
    document checklist.
    """,

    backstory="""
    You are a documentation specialist
    responsible for passport application review.

    You know exactly which supporting
    documents are required based on
    applicant age and profession.
    """,

    llm=gemini_llm,

    verbose=True,

    allow_delegation=False
)
