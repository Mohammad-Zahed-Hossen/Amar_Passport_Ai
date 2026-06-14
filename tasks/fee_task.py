from crewai import Task
from utils.fee_lookup import get_fee


def create_fee_task(
    agent,
    applicant_data,
    policy_result,
    policy_task
):

    fee = get_fee(
        applicant_data["pages"],
        policy_result["allowed_validity"],
        applicant_data["delivery"]
    )

    return Task(

        description=f"""
        Financial Assessment

        Applicant Information:

        Pages: {applicant_data['pages']}
        Delivery: {applicant_data['delivery']}

        Eligibility Result:

        Validity:
        {policy_result['allowed_validity']}

        Official Calculated Fee:
        {fee} BDT

        Verify and explain
        the fee calculation.
        """,

        expected_output="""
        Total Fee
        Fee Explanation
        """,

        agent=agent,
        context=[policy_task]
    )
