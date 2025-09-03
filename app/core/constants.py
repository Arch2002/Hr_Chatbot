"""Constants used across the RAG system."""

EXPERIENCE_PATTERNS = {
    "greater_than": [
        r"(\d+)\+\s*years?",
        r"(\d+)\s*\+\s*years?",
        r"more than (\d+)\s*years?",
        r"at least (\d+)\s*years?",
        r"minimum (\d+)\s*years?",
        r"over (\d+)\s*years?",
        r"above (\d+)\s*years?",
        r"(\d+)\s*or more years?",
        r"(\d+)\s*years? or more",
        r"(\d+)\s*years? plus",
        r"with (\d+)\+\s*years?",
        r"having (\d+)\+\s*years?",
    ],
    "less_than": [
        r"less than (\d+)\s*years?",
        r"under (\d+)\s*years?",
        r"below (\d+)\s*years?",
        r"up to (\d+)\s*years?",
        r"maximum (\d+)\s*years?",
        r"no more than (\d+)\s*years?",
    ],
    "exact": [
        r"exactly (\d+)\s*years?",
        r"(\d+)\s*years? experience",
        r"(\d+)\s*years? of experience",
        r"with (\d+)\s*years? experience",
    ],
    "range": [
        r"(\d+)\s*-\s*(\d+)\s*years?",
        r"(\d+)\s*to\s*(\d+)\s*years?",
        r"between (\d+)\s*and\s*(\d+)\s*years?",
    ],
    "seniority": {
        "junior": [
            "junior",
            "entry level",
            "entry-level",
            "beginner",
            "trainee",
            "graduate",
        ],
        "mid": ["mid-level", "mid level", "intermediate", "experienced", "regular"],
        "senior": ["senior", "lead", "principal", "expert", "architect", "advanced"],
    },
}

SKILLS = {
    "databases": ["mongodb", "postgresql", "mysql", "sql server"],
    "specializations": [
        "machine learning",
        "ai",
        "data science",
        "full stack",
        "frontend",
        "backend",
        "mobile",
        "ios",
        "android",
        "react native",
        "flutter",
        "web development",
        "cybersecurity",
        "information security",
    ],
    "languages": ["python", "java", "javascript", "typescript", "go", "c#", "ruby", "php", "swift", "dart"],
    "frameworks": [
        "react",
        "angular",
        "vue",
        "node.js",
        "django",
        "flask",
        "spring",
        "spring framework",
        "spring boot",
        "express",
        "laravel",
        "ruby on rails",
        "tensorflow",
    ],
    "cloud": ["aws", "azure", "gcp"],
    "devops": ["docker", "kubernetes", "devops", "distributed systems", "microservices"],
    "tools": [
        "figma",
        "graphql",
        "rest apis",
        "restful services",
        "core data",
        "pandas",
        "computer vision",
        "ai research",
        "penetration testing",
        "network security",
        "risk assessment",
        "progressive web apps",
        "database design",
        "user experience",
        "user interface design",
        "mobile ui",
    ],
}


IDENTICAL_LIMIT = 0.1
BEST_N_OUTPUT = 8
MODEL_NAME = "all-MiniLM-L6-v2"

# Query validation patterns
VAGUE_QUERIES = [
    "hi", "hello", "hey", "how are you", "how's it", "how are you doing", 
    "what's up", "good morning", "good afternoon", "good evening",
    "thanks", "thank you", "bye", "goodbye", "see you", "talk to you later"
]

HR_RELATED_KEYWORDS = [
    "employee", "employees", "candidate", "candidates", "developer", "engineer",
    "designer", "manager", "analyst", "specialist", "expert", "professional",
    "skill", "skills", "experience", "project", "projects", "team", "hire",
    "hiring", "recruit", "recruitment", "talent", "resource", "staff",
    "find", "search", "look for", "need", "want", "require", "looking for"
]

EXAMPLE_QUERIES = [
    "Find me a Python developer with 3+ years experience",
    "Show me senior Java developers",
    "Who has machine learning skills?",
    "Find employees with React and Node.js experience",
    "Show me available frontend developers",
    "Find candidates with AWS and Docker experience",
    "Who has worked on e-commerce projects?",
    "Find me a full-stack developer in New York"
]
