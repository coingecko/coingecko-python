# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.onchain.networks import stats_chart_get_params
from ....types.onchain.networks.stats_chart_get_response import StatsChartGetResponse

__all__ = ["StatsChartResource", "AsyncStatsChartResource"]


class StatsChartResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> StatsChartResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return StatsChartResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StatsChartResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return StatsChartResourceWithStreamingResponse(self)

    def get(
        self,
        network: str,
        *,
        days: int | Omit = omit,
        interval: Literal["daily"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StatsChartGetResponse:
        """
        To get the daily DEX volume, transactions, unique traders and active DEX count
        based on the provided network

        Args:
          days:
              Data up to number of days ago, including today. Default value: 30 Valid values:
              1...365

          interval: Data interval. Default value: daily

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not network:
            raise ValueError(f"Expected a non-empty value for `network` but received {network!r}")
        return self._get(
            path_template("/onchain/networks/{network}/stats_chart", network=network),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "days": days,
                        "interval": interval,
                    },
                    stats_chart_get_params.StatsChartGetParams,
                ),
            ),
            cast_to=StatsChartGetResponse,
        )


class AsyncStatsChartResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncStatsChartResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStatsChartResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStatsChartResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return AsyncStatsChartResourceWithStreamingResponse(self)

    async def get(
        self,
        network: str,
        *,
        days: int | Omit = omit,
        interval: Literal["daily"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StatsChartGetResponse:
        """
        To get the daily DEX volume, transactions, unique traders and active DEX count
        based on the provided network

        Args:
          days:
              Data up to number of days ago, including today. Default value: 30 Valid values:
              1...365

          interval: Data interval. Default value: daily

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not network:
            raise ValueError(f"Expected a non-empty value for `network` but received {network!r}")
        return await self._get(
            path_template("/onchain/networks/{network}/stats_chart", network=network),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "days": days,
                        "interval": interval,
                    },
                    stats_chart_get_params.StatsChartGetParams,
                ),
            ),
            cast_to=StatsChartGetResponse,
        )


class StatsChartResourceWithRawResponse:
    def __init__(self, stats_chart: StatsChartResource) -> None:
        self._stats_chart = stats_chart

        self.get = to_raw_response_wrapper(
            stats_chart.get,
        )


class AsyncStatsChartResourceWithRawResponse:
    def __init__(self, stats_chart: AsyncStatsChartResource) -> None:
        self._stats_chart = stats_chart

        self.get = async_to_raw_response_wrapper(
            stats_chart.get,
        )


class StatsChartResourceWithStreamingResponse:
    def __init__(self, stats_chart: StatsChartResource) -> None:
        self._stats_chart = stats_chart

        self.get = to_streamed_response_wrapper(
            stats_chart.get,
        )


class AsyncStatsChartResourceWithStreamingResponse:
    def __init__(self, stats_chart: AsyncStatsChartResource) -> None:
        self._stats_chart = stats_chart

        self.get = async_to_streamed_response_wrapper(
            stats_chart.get,
        )
