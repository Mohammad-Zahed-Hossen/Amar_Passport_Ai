from crewai import Task


def create_policy_task(agent, applicant_data):

    return Task(

        description=f"""
        Evaluate the passport eligibility.

        Applicant Information:

        Age: {applicant_data['age']}
        Requested Validity: {applicant_data['requested_validity']}

        Rules:

        - Under 18 → only 5-year passport
        - Age 18 to 65 → 10-year passport
        - Above 65 → 5-year passport

        Identification:

        - Under 18 → Birth Registration
        - Others → NID

        Detect any rule violations.

        Return:
        Allowed Validity,
        Required Identification,
        Warning Message (if any).
        """,

        expected_output="""
        Structured eligibility report including:
        Allowed Validity,
        Required Identification,
        Warning.
        """,

        agent=agent
    )
