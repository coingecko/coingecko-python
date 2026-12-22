# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["PnlChartGetParams"]


class PnlChartGetParams(TypedDict, total=False):
    networks: Required[str]
    """Query PnL by networks, comma-separated if more than one.

    \\**refers to
    [supported networks](/reference/wallet-pnl-chart#supported-networks).
    """

    days: int
    """Data up to number of days ago, including today.

    Default value: 30 Valid values: 1...365
    """

    interval: Literal["daily"]
    """Data interval. Default value: daily"""
