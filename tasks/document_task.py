from crewai import Task
from utils.document_lookup import get_required_documents


def create_document_task(
    agent,
    applicant_data
):

    documents = get_required_documents(
        applicant_data["age"],
        applicant_data["profession"]
    )

    return Task(

        description=f"""
        Generate passport document checklist.

        Applicant:

        Age: {applicant_data['age']}
        Profession: {applicant_data['profession']}

        Required Documents:

        {documents}

        Explain why these documents
        are required.
        """,

        expected_output="""
        Complete document checklist
        with explanations.
        """,

        agent=agent
    )
