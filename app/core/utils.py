"""Utility functions for the RAG system."""

from typing import List, Tuple
from app.models.employee import Employee
from app.core.constants import SKILLS, VAGUE_QUERIES, EXAMPLE_QUERIES


def create_helpful_response(query: str) -> str:
    """Create a helpful response for vague greetings."""
    return f"""Hello! 👋 I'm your HR Employee Finder assistant. 

I'm designed to help you find the right employees based on their skills, experience, and project history. 

Here are some examples of what you can ask me:

💡 **Try these queries:**
{chr(10).join([f"• {example}" for example in EXAMPLE_QUERIES[:4]])}

🔍 **You can search by:**
• Technical skills (Python, Java, React, etc.)
• Experience level (junior, mid-level, senior)
• Years of experience (3+ years, 5-7 years, etc.)
• Project types (e-commerce, mobile apps, etc.)

How can I help you find the perfect candidate today?"""


def extract_skills_from_query(query: str) -> List[str]:
    """Extract skill requirements from query."""
    found_skills = []
    query_lower = query.lower()

    all_skills = []
    for category in SKILLS.values():
        all_skills.extend(category)

    for skill in all_skills:
        if skill in query_lower:
            found_skills.append(skill)

    return found_skills


def create_employee_text(employee: Employee) -> str:
    """Create a searchable text representation of an employee."""
    return (
        f"{employee.name} is a {employee.specialization} based in {employee.location} with {employee.experience_years} years of experience. "
        f"Their skills include {', '.join(employee.skills)} and they have worked on projects like {', '.join(employee.projects)}. "
        f"Current status: {employee.availability}"
    )


def is_vague_query(query: str) -> bool:
    """Check if the query is a vague greeting that should be handled specially."""
    query_lower = query.lower().strip()

    # Only check for exact vague greeting matches
    return query_lower in VAGUE_QUERIES


def create_response_message(query: str, employees: List[Employee]) -> str:
    """Create a natural language response message."""
    if not employees:
        if is_vague_query(query):
            return create_helpful_response(query)
        else:
            return "I couldn't find any employees matching your criteria. Please try rephrasing your query with more specific skills, experience levels, or requirements."

    sorted_employees = sorted(employees, key=lambda x: x.experience_years, reverse=True)

    message = f"Based on your query '{query}', I found {len(sorted_employees)} relevant candidates:\n\n"

    for emp in sorted_employees:
        exp_level = ""
        if emp.experience_years <= 3:
            exp_level = "Junior"
        elif emp.experience_years <= 7:
            exp_level = "Mid-Level"
        else:
            exp_level = "Senior"

        availability_status = (
            "Available" if emp.availability == "available" else "Unavailable"
        )

        message += (
            f"• **{emp.name}** - {exp_level} {emp.specialization}\n"
            f"  Location: {emp.location}\n"
            f"  Experience: {emp.experience_years} years\n"
            f"  Skills: {', '.join(emp.skills)}\n"
            f"  Notable Projects: {', '.join(emp.projects[:2])}{'...' if len(emp.projects) > 2 else ''}\n\n"
        )

    return message
