from crewai import Crew

from agents.policy_guardian import policy_guardian
from agents.fee_calculator import fee_calculator
from agents.document_architect import document_architect
from agents.report_generator import report_generator

from tasks.policy_task import create_policy_task
from tasks.fee_task import create_fee_task
from tasks.document_task import create_document_task
from tasks.report_task import create_report_task


applicant = {
    "age": 24,
    "requested_validity": "10 Years",
    "pages": 64,
    "delivery": "express",
    "profession": "private_sector"
}


policy_task = create_policy_task(
    policy_guardian,
    applicant
)

policy_result = {
    "allowed_validity": "10 Years",
    "required_id": "NID"
}

fee_task = create_fee_task(
    fee_calculator,
    applicant,
    policy_result,
    policy_task
)

document_task = create_document_task(
    document_architect,
    applicant
)

report_task = create_report_task(
    report_generator,
    applicant,
    [
        policy_task,
        fee_task,
        document_task
    ]
)

crew = Crew(
    agents=[
        policy_guardian,
        fee_calculator,
        document_architect,
        report_generator
    ],

    tasks=[
        policy_task,
        fee_task,
        document_task,
        report_task
    ],

    verbose=True
)

result = crew.kickoff()

print("\n" + "=" * 80)
print("RAW RESULT")
print("=" * 80)
print(str(result))

with open("passport_report.md", "w", encoding="utf-8") as f:
    f.write(str(result))

print("\nReport saved to passport_report.md")