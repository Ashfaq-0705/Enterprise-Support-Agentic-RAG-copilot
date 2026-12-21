"""LangGraph state definition for the agentic RAG workflow."""
from typing import TypedDict

# TODO: question, documents, web_results, route, kb_grade, web_grade,
#       retries, answer, decision_path
class GraphState(TypedDict, total=False):
    question: str
