# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["StatsChartGetParams"]


class StatsChartGetParams(TypedDict, total=False):
    days: int
    """Data up to number of days ago, including today.

    Default value: 30 Valid values: 1...365
    """

    interval: Literal["daily"]
    """Data interval. Default value: daily"""
