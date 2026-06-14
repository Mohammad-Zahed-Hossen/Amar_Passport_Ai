from crewai import Task


def create_report_task(
    agent,
    applicant_data,
    context_tasks
):

    return Task(

        description=f"""
        Create a final passport readiness report.

        Applicant:

        Age: {applicant_data['age']}
        Profession: {applicant_data['profession']}
        Pages: {applicant_data['pages']}
        Delivery: {applicant_data['delivery']}

        Use outputs from all previous tasks.

        Generate EXACTLY this table format:

        | Category | Detail |
        |----------|--------|
        | Validity | VALUE |
        | Required ID | VALUE |
        | Delivery Type | VALUE |
        | Page Count | VALUE |
        | Total Fee | VALUE |
        | Documents | VALUE |

        Do not use bullet points.
        Do not omit any columns.
        Do not add extra table rows.
        After the table, write a Bangla summary.
        """,

        expected_output="""
        Final Passport Readiness Report

        English Markdown Table with exact columns

        Bangla Summary
        """,

        agent=agent,
        context=context_tasks
    )