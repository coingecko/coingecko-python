# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["DerivativeGetLiquidationHeatmapParams"]


class DerivativeGetLiquidationHeatmapParams(TypedDict, total=False):
    coin_id: Required[Literal["bitcoin", "ethereum", "solana", "binancecoin", "ripple"]]
    """Coin ID."""

    exchange_id: Required[Literal["binance_futures", "bybit", "gate_futures"]]
    """Derivatives exchange ID."""

    duration: Literal["12h", "24h", "3d", "7d", "30d"]
    """Time range. Default: 24h"""

    model: Literal["a", "b"]
    """Liquidation model. Default: a"""
