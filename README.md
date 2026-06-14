# Amar Passport AI Agent 🇧🇩

A Multi-Agent System (MAS) built with CrewAI that acts as a virtual consular officer for Bangladesh e-Passport applicants.

The system analyzes an applicant's profile and generates a Passport Readiness Report by determining eligibility, calculating fees, validating required documents, and producing a final report in both English and Bangla.

---

## Project Overview

Navigating the Bangladesh E-Passport application process can be confusing because requirements vary based on age, profession, passport validity, page count, and delivery speed.

This project uses CrewAI to coordinate multiple specialized AI agents that collaborate to assist passport applicants.

### Features

* Passport eligibility verification
* Passport validity determination (5 Years / 10 Years)
* Identification requirement verification
* Passport fee calculation using local database
* Customized document checklist generation
* English Passport Readiness Report
* Bangla Summary Report
* Error handling for invalid requests
* Local database fallback support

---

## Multi-Agent Architecture

The system consists of four specialized agents:

### 1. Policy Guardian

**Role:** Bangladesh Passport Policy Expert

**Responsibilities:**

* Verify applicant eligibility
* Determine passport validity
* Determine required identification documents
* Detect policy violations

#### Example

Input:

```text
Age: 15
Requested Validity: 10 Years
```

Output:

```text
Allowed Validity: 5 Years
Required Identification: Birth Registration
Warning: Applicant under 18 cannot receive a 10-year passport.
```

---

### 2. Chancellor of the Exchequer

**Role:** Financial Auditor

**Responsibilities:**

* Calculate passport fees
* Verify fee structure
* Explain fee calculation

Fee calculations are performed using the local database and then validated by the AI agent.

---

### 3. Document Architect

**Role:** Documentation Officer

**Responsibilities:**

* Generate customized document checklist
* Explain why each document is required

Examples:

#### Adult Applicant

```text
NID Card
Application Summary
Payment Slip
```

#### Minor Applicant

```text
Birth Registration (English)
Parents NID
3R Photo
```

#### Government Employee

```text
NOC
NID
Application Summary
Payment Slip
```

---

### 4. Virtual Consular Officer

**Role:** Report Generator

**Responsibilities:**

* Combine outputs from all previous agents
* Generate final Passport Readiness Report
* Produce English Markdown Table
* Produce Bangla Summary

---

## System Architecture

```text
                         User Profile
                                │
                                ▼
                    ┌────────────────────┐
                    │ Policy Guardian    │
                    │ Eligibility Check  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Fee Calculator     │
                    │ Fee Verification   │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Document Architect │
                    │ Checklist Builder  │
                    └─────────┬──────────┘
                              │
                              ▼
                    ┌────────────────────┐
                    │ Report Generator   │
                    │ Final Report       │
                    └─────────┬──────────┘
                              │
                              ▼
                Passport Readiness Report
```

---

## Workflow

### Step 1

User submits profile:

```json
{
  "age": 24,
  "profession": "private_sector",
  "requested_validity": "10 Years",
  "pages": 64,
  "delivery": "express"
}
```

### Step 2

Policy Guardian evaluates:

* Eligibility
* Validity period
* Required identification

### Step 3

Fee Calculator determines:

* Passport fee
* Delivery charge
* Total payable amount

### Step 4

Document Architect generates:

* Required documents
* Supporting document explanations

### Step 5

Report Generator creates:

* English Markdown Table
* Bangla Summary

---

## Project Structure

```text
amar_passport_ai/
│
├── main.py
│
├── agents/
│   ├── policy_guardian.py
│   ├── fee_calculator.py
│   ├── document_architect.py
│   └── report_generator.py
│
├── tasks/
│   ├── policy_task.py
│   ├── fee_task.py
│   ├── document_task.py
│   └── report_task.py
│
├── data/
│   └── passport_db.json
│
├── utils/
│   ├── fallback_loader.py
│   ├── fee_lookup.py
│   ├── document_lookup.py
│   └── llm_config.py
│
├── .env
│
├── requirements.txt
│
└── README.md
```

---

## Local Database

The system includes a local JSON database for:

### Passport Fees

```json
{
  "48_pages": {},
  "64_pages": {}
}
```

### Required Documents

```json
{
  "adult": [],
  "minor_under_18": [],
  "government_staff": []
}
```

---

## Fallback Mechanism

If external data retrieval fails, the system automatically loads data from:

```text
data/passport_db.json
```

This ensures uninterrupted operation and satisfies the assignment fallback requirement.

---

## Error Handling

The system detects policy inconsistencies.

### Example

Applicant:

```text
Age: 15
Requested Validity: 10 Years
```

Result:

```text
Warning:
Applicant under 18 cannot receive a 10-year passport.
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd amar_passport_ai
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Get your API key from:

https://aistudio.google.com/app/apikey

---

## Running the Project

```bash
python main.py
```

---

## Sample Output

### English Report

| Field       | Value                                       |
| ----------- | ------------------------------------------- |
| Validity    | 10 Years                                    |
| Required ID | NID                                         |
| Delivery    | Express                                     |
| Pages       | 64                                          |
| Total Fee   | 10350 BDT                                   |
| Documents   | NID Card, Application Summary, Payment Slip |

---

### বাংলা সারসংক্ষেপ

```text
আপনি ১০ বছরের ৬৪ পৃষ্ঠার ই-পাসপোর্টের জন্য যোগ্য।

প্রয়োজনীয় কাগজপত্র:

- NID Card
- Application Summary
- Payment Slip

মোট ফি: ১০,৩৫০ টাকা।
```

---

## Technologies Used

* Python
* CrewAI
* Google Gemini
* JSON Database
* dotenv
* Pydantic

---

## Author

Developed as part of the Applied AI with Multi-Agent Systems (CrewAI) assignment.
