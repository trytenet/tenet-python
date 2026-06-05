"""
Tenet Python SDK — runtime authority for AI agents.

The wedge persona builds on LangGraph/LangChain (both Python), so this is
the primary, first-class SDK. Mirrors the `/v1/execute` contract and the
TypeScript SDK's `execute()` surface.

Quickstart
----------
    from tenet import TenetClient

    tenet = TenetClient(api_key="tnt_...")  # or TENET_API_KEY env

    decision = tenet.execute(
        service="github",
        tool_name="github.repos.delete",
        arguments={"owner": "acme", "repo": "old"},
        context={"env": "production"},
    )

    if decision.allowed:
        ...  # safe to proceed
    elif decision.escalated:
        ...  # paused for human approval (decision.review_id)
    elif decision.blocked:
        ...  # refused by policy
"""

from .client import TenetClient
from .models import Decision, Outcome
from .errors import TenetError, TenetAuthError, TenetAPIError

__all__ = [
    "TenetClient",
    "Decision",
    "Outcome",
    "TenetError",
    "TenetAuthError",
    "TenetAPIError",
]

__version__ = "0.1.0"
