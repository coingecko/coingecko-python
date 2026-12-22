# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from ...._models import BaseModel

__all__ = ["StatsChartGetResponse", "Data", "DataAttributes", "DataAttributesBucket"]


class DataAttributesBucket(BaseModel):
    active_dexes_count: int
    """Number of DEXes with at least one swap"""

    timestamp: datetime
    """Start of the UTC day"""

    tx_count: int
    """Number of swaps (buys and sells)"""

    unique_traders: int
    """Number of unique wallets that swapped"""

    volume_usd: str
    """DEX volume in USD"""


class DataAttributes(BaseModel):
    buckets: List[DataAttributesBucket]
    """Daily DEX stats, oldest first"""

    last_updated_at: datetime
    """Last recomputed time of the latest daily bucket"""


class Data(BaseModel):
    id: str
    """Network ID"""

    attributes: DataAttributes

    type: str
    """Resource type"""


class StatsChartGetResponse(BaseModel):
    data: Data
