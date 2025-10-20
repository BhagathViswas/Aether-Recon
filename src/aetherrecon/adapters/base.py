from abc import ABC, abstractmethod
from typing import List
from ..model.asset import Asset

class BaseAdapter(ABC):
    """
    Adapter interface: find assets related to a given target.
    All adapters must be read-only and non-destructive.
    """

    @abstractmethod
    async def find(self, target: str, fast: bool = False) -> List[Asset]:
        """
        Asynchronously return a list of Asset objects related to `target`.
        """
        raise NotImplementedError()
