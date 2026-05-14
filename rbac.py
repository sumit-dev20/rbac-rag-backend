"""
Role-Based Access Control (RBAC) configuration for internal company chatbot.
Defines roles, permissions, and user credentials.
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Dict


# -----------Roles--------------------------------------------------------------
class Role(str, Enum):
    C_LEVEL = "c_level"
    FINANCE = "finance"
    HR = "hr"
    MARKETING = "marketing"
    ENGINEERING = "engineering"


# -----------Data categories----------------------------------------------------
class DataCategory(str, Enum):
    FINANCIAL_REPORTS = "financial_reports"
    MARKETING_EXPENSES = "marketing_expenses"
    EMPLOYEE_DATA = "employee_data"
    PAYROLL = "payroll"
    PRODUCT_ROADMAP = "product_roadmap"
    ENGINEERING_DOCS = "engineering_docs"
    COMPANY_OVERVIEW = "company_overview"


# ------------Permission matrix--------------------------------------------------
ROLE_PERMISSIONS: Dict[Role, List[DataCategory]] = {
    Role.C_LEVEL: [
        DataCategory.FINANCIAL_REPORTS,
        DataCategory.MARKETING_EXPENSES,
        DataCategory.EMPLOYEE_DATA,
        DataCategory.PAYROLL,
        DataCategory.ENGINEERING_DOCS,
        DataCategory.COMPANY_OVERVIEW,
    ],
    Role.FINANCE: [
        DataCategory.FINANCIAL_REPORTS,
        DataCategory.MARKETING_EXPENSES,
        DataCategory.COMPANY_OVERVIEW,
    ],
    Role.HR: [
        DataCategory.EMPLOYEE_DATA,
        DataCategory.PAYROLL,
        DataCategory.COMPANY_OVERVIEW,
    ],
    Role.MARKETING: [DataCategory.MARKETING_EXPENSES, DataCategory.COMPANY_OVERVIEW],
    Role.ENGINEERING: [
        DataCategory.PRODUCT_ROADMAP,
        DataCategory.ENGINEERING_DOCS,
        DataCategory.COMPANY_OVERVIEW,
    ],
}


# ---------Demo user registry-----------------------------------------------------------
@dataclass
class User:
    username: str
    password: str  # plain-text for demo; use hashed passwords in production
    display_name: str
    role: Role
    avatar: str  # emoji shorthand
    can_upload: bool = False    # only admins/managers can ingest documents


USERS: Dict[str, User] = {
    "ceo@nexacorp.com": User(
        "ceo@nexacorp.com", "ceo123", "Alexandra Chen", Role.C_LEVEL, "👑", can_upload=True
    ),
    "cfo@nexacorp.com": User(
        "cfo@nexacorp.com", "cfo123", "Marcus Webb", Role.C_LEVEL, "👑", can_upload=True
    ),
    "finance1@nexacorp.com": User(
        "finance1@nexacorp.com", "fin123", "Priya Sharma", Role.FINANCE, "💼", can_upload=True
    ),
    "finance2@nexacorp.com": User(
        "finance2@nexacorp.com", "fin456", "Daniel Park", Role.FINANCE, "💼"
    ),
    "hr1@nexacorp.com": User(
        "hr1@nexacorp.com", "hr123", "Sofia Martinez", Role.HR, "🧑‍💼", can_upload=True
    ),
    "hr2@nexacorp.com": User(
        "hr2@nexacorp.com", "hr456", "James Okonkwo", Role.HR, "🧑‍💼"
    ),
    "marketing1@nexacorp.com": User(
        "marketing1@nexacorp.com", "mkt123", "Rachel Liu", Role.MARKETING, "📢", can_upload=True
    ),
    "eng1@nexacorp.com": User(
        "eng1@nexacorp.com", "eng123", "Arjun Patel", Role.ENGINEERING, "⚙️", can_upload=True
    ),
}

ROLE_LABELS = {
    Role.C_LEVEL:     "C-Level Executive",
    Role.FINANCE:     "Finance Team",
    Role.HR:          "HR Team",
    Role.MARKETING:   "Marketing Team",
    Role.ENGINEERING: "Engineering Team",
}

ROLE_COLORS = {
    Role.C_LEVEL:     "#FFD700",
    Role.FINANCE:     "#4FC3F7",
    Role.HR:          "#A5D6A7",
    Role.MARKETING:   "#FF8A65",
    Role.ENGINEERING: "#CE93D8",
}

CATEGORY_LABELS = {
    DataCategory.FINANCIAL_REPORTS:  "Financial Reports",
    DataCategory.MARKETING_EXPENSES: "Marketing Expenses",
    DataCategory.EMPLOYEE_DATA:      "Employee Data",
    DataCategory.PAYROLL:            "Payroll",
    DataCategory.PRODUCT_ROADMAP:    "Product Roadmap",
    DataCategory.ENGINEERING_DOCS:   "Engineering Docs",
    DataCategory.COMPANY_OVERVIEW:   "Company Overview",
}

CATEGORY_ICONS = {
    DataCategory.FINANCIAL_REPORTS:  "📊",
    DataCategory.MARKETING_EXPENSES: "📣",
    DataCategory.EMPLOYEE_DATA:      "👥",
    DataCategory.PAYROLL:            "💰",
    DataCategory.PRODUCT_ROADMAP:    "🗺️",
    DataCategory.ENGINEERING_DOCS:   "🔧",
    DataCategory.COMPANY_OVERVIEW:   "🏢",
}

# Derive allowed_roles list for a given category (used when storing vectors)
CATEGORY_ALLOWED_ROLES: Dict[DataCategory, List[str]] = {
    cat: [role.value for role, perms in ROLE_PERMISSIONS.items() if cat in perms]
    for cat in DataCategory
}


def authenticate(username: str, password: str) -> "User | None":
    user = USERS.get(username.lower().strip())
    if user and user.password == password:
        return user
    return None


def get_accessible_categories(role: Role) -> List[DataCategory]:
    return ROLE_PERMISSIONS.get(role, [])


def can_access(role: Role, category: DataCategory) -> bool:
    return category in get_accessible_categories(role)
