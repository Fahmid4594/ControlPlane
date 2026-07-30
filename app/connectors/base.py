from typing import Any, Protocol 

class EvidenceConnextor(Protocol):

    async def collect(self) -> dict[str, Any]:
        ...