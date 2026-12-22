# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .pnl import (
    PnlResource,
    AsyncPnlResource,
    PnlResourceWithRawResponse,
    AsyncPnlResourceWithRawResponse,
    PnlResourceWithStreamingResponse,
    AsyncPnlResourceWithStreamingResponse,
)
from .balances import (
    BalancesResource,
    AsyncBalancesResource,
    BalancesResourceWithRawResponse,
    AsyncBalancesResourceWithRawResponse,
    BalancesResourceWithStreamingResponse,
    AsyncBalancesResourceWithStreamingResponse,
)
from .pnl_chart import (
    PnlChartResource,
    AsyncPnlChartResource,
    PnlChartResourceWithRawResponse,
    AsyncPnlChartResourceWithRawResponse,
    PnlChartResourceWithStreamingResponse,
    AsyncPnlChartResourceWithStreamingResponse,
)
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource

__all__ = ["WalletsResource", "AsyncWalletsResource"]


class WalletsResource(SyncAPIResource):
    @cached_property
    def balances(self) -> BalancesResource:
        return BalancesResource(self._client)

    @cached_property
    def pnl(self) -> PnlResource:
        return PnlResource(self._client)

    @cached_property
    def pnl_chart(self) -> PnlChartResource:
        return PnlChartResource(self._client)

    @cached_property
    def with_raw_response(self) -> WalletsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return WalletsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WalletsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return WalletsResourceWithStreamingResponse(self)


class AsyncWalletsResource(AsyncAPIResource):
    @cached_property
    def balances(self) -> AsyncBalancesResource:
        return AsyncBalancesResource(self._client)

    @cached_property
    def pnl(self) -> AsyncPnlResource:
        return AsyncPnlResource(self._client)

    @cached_property
    def pnl_chart(self) -> AsyncPnlChartResource:
        return AsyncPnlChartResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncWalletsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/coingecko/coingecko-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWalletsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWalletsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/coingecko/coingecko-python#with_streaming_response
        """
        return AsyncWalletsResourceWithStreamingResponse(self)


class WalletsResourceWithRawResponse:
    def __init__(self, wallets: WalletsResource) -> None:
        self._wallets = wallets

    @cached_property
    def balances(self) -> BalancesResourceWithRawResponse:
        return BalancesResourceWithRawResponse(self._wallets.balances)

    @cached_property
    def pnl(self) -> PnlResourceWithRawResponse:
        return PnlResourceWithRawResponse(self._wallets.pnl)

    @cached_property
    def pnl_chart(self) -> PnlChartResourceWithRawResponse:
        return PnlChartResourceWithRawResponse(self._wallets.pnl_chart)


class AsyncWalletsResourceWithRawResponse:
    def __init__(self, wallets: AsyncWalletsResource) -> None:
        self._wallets = wallets

    @cached_property
    def balances(self) -> AsyncBalancesResourceWithRawResponse:
        return AsyncBalancesResourceWithRawResponse(self._wallets.balances)

    @cached_property
    def pnl(self) -> AsyncPnlResourceWithRawResponse:
        return AsyncPnlResourceWithRawResponse(self._wallets.pnl)

    @cached_property
    def pnl_chart(self) -> AsyncPnlChartResourceWithRawResponse:
        return AsyncPnlChartResourceWithRawResponse(self._wallets.pnl_chart)


class WalletsResourceWithStreamingResponse:
    def __init__(self, wallets: WalletsResource) -> None:
        self._wallets = wallets

    @cached_property
    def balances(self) -> BalancesResourceWithStreamingResponse:
        return BalancesResourceWithStreamingResponse(self._wallets.balances)

    @cached_property
    def pnl(self) -> PnlResourceWithStreamingResponse:
        return PnlResourceWithStreamingResponse(self._wallets.pnl)

    @cached_property
    def pnl_chart(self) -> PnlChartResourceWithStreamingResponse:
        return PnlChartResourceWithStreamingResponse(self._wallets.pnl_chart)


class AsyncWalletsResourceWithStreamingResponse:
    def __init__(self, wallets: AsyncWalletsResource) -> None:
        self._wallets = wallets

    @cached_property
    def balances(self) -> AsyncBalancesResourceWithStreamingResponse:
        return AsyncBalancesResourceWithStreamingResponse(self._wallets.balances)

    @cached_property
    def pnl(self) -> AsyncPnlResourceWithStreamingResponse:
        return AsyncPnlResourceWithStreamingResponse(self._wallets.pnl)

    @cached_property
    def pnl_chart(self) -> AsyncPnlChartResourceWithStreamingResponse:
        return AsyncPnlChartResourceWithStreamingResponse(self._wallets.pnl_chart)
