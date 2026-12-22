# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["DerivativeGetResponse", "DerivativeGetResponseItem"]


class DerivativeGetResponseItem(BaseModel):
    basis: float
    """Difference of derivative price and index price"""

    coin_id: Optional[str] = None
    """Derivative underlying asset coin ID"""

    contract_type: str
    """Derivative contract type"""

    exchange_id: str
    """Derivative exchange ID"""

    expired_at: Optional[float] = None
    """Derivative expiry time in UNIX timestamp"""

    funding_rate: float
    """Derivative funding rate"""

    index: float
    """Derivative underlying asset price"""

    index_id: str
    """Identifier of the derivative's underlying index"""

    last_traded_at: float
    """Derivative last traded time in UNIX timestamp"""

    market: str
    """Derivative market name"""

    open_interest: float
    """Derivative open interest"""

    price: str
    """Derivative ticker price"""

    price_percentage_change_24h: float
    """Derivative ticker price percentage change in 24 hours"""

    rwa_id: Optional[str] = None
    """Derivative underlying asset RWA ID"""

    spread: float
    """Derivative bid-ask spread"""

    symbol: str
    """Derivative ticker symbol"""

    volume_24h: float
    """Derivative trading volume in 24 hours"""


DerivativeGetResponse: TypeAlias = List[DerivativeGetResponseItem]
