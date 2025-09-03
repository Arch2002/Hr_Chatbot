"""Filter functionality for the RAG system."""

from typing import List, Tuple, Optional, Dict, Any
import re
from app.models.employee import Employee
from app.core.constants import EXPERIENCE_PATTERNS


class QueryFilters:
    @staticmethod
    def extract_experience_filter(
        query: str,
    ) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
        """Extract experience filter from query with enhanced pattern matching."""
        query_lower = query.lower()

        # Check for seniority keywords first
        seniority_result = QueryFilters._extract_seniority_filter(query_lower)
        if seniority_result:
            return seniority_result, "seniority"

        # Check for range patterns
        for pattern in EXPERIENCE_PATTERNS["range"]:
            match = re.search(pattern, query_lower)
            if match:
                min_years = int(match.group(1))
                max_years = int(match.group(2))
                return {"min": min_years, "max": max_years}, "range"

        # Check for exact patterns
        for pattern in EXPERIENCE_PATTERNS["exact"]:
            match = re.search(pattern, query_lower)
            if match:
                return {"years": int(match.group(1))}, "exact"

        # Check for greater than patterns
        for pattern in EXPERIENCE_PATTERNS["greater_than"]:
            match = re.search(pattern, query_lower)
            if match:
                return {"years": int(match.group(1))}, ">="

        # Check for less than patterns
        for pattern in EXPERIENCE_PATTERNS["less_than"]:
            match = re.search(pattern, query_lower)
            if match:
                return {"years": int(match.group(1))}, "<"

        return None, None

    @staticmethod
    def _extract_seniority_filter(query_lower: str) -> Optional[Dict[str, Any]]:
        """Extract seniority level from query."""
        seniority_patterns = EXPERIENCE_PATTERNS["seniority"]

        for level, keywords in seniority_patterns.items():
            for keyword in keywords:
                if keyword in query_lower:

                    if level == "junior":
                        return {"min": 0, "max": 3}
                    elif level == "mid":
                        return {"min": 3, "max": 7}
                    elif level == "senior":
                        return {"min": 7, "max": 20}

        return None

    @staticmethod
    def filter_by_experience(
        employees: List[Employee], filter_data: Dict[str, Any], operator: str
    ) -> List[Employee]:
        """Filter employees by experience with enhanced logic."""
        if operator == "seniority" or operator == "range":
            min_years = filter_data.get("min", 0)
            max_years = filter_data.get("max", 100)
            return [
                emp
                for emp in employees
                if min_years <= emp.experience_years <= max_years
            ]

        elif operator == "exact":
            years = filter_data["years"]

            return [emp for emp in employees if abs(emp.experience_years - years) <= 1]

        elif operator == ">=":
            years = filter_data["years"]
            return [emp for emp in employees if emp.experience_years >= years]

        elif operator == "<":
            years = filter_data["years"]
            return [emp for emp in employees if emp.experience_years < years]

        return employees

    @staticmethod
    def filter_by_skills(
        employees: List[Employee], required_skills: List[str]
    ) -> List[Employee]:
        """Filter employees by required skills."""
        if not required_skills:
            return employees

        filtered_employees = []
        for emp in employees:
            emp_skills = [skill.lower() for skill in emp.skills]
            if all(skill.lower() in emp_skills for skill in required_skills):
                filtered_employees.append(emp)

        return filtered_employees
