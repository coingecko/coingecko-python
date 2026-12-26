#!/usr/bin/env -S rye run python
"""What would a Solana wallet actually fetch if it sold everything now?

Wallets value each token at its last trade. For long-tail tokens with thin
pools, selling pushes the price down as you go, so the real exit is lower.
This example prices each position on the way out from two onchain endpoints:

- /onchain/wallets/{address}/balances: holdings, value, and
  total_reserve_in_usd (liquidity across all of a token's pools)
- /onchain/networks/solana/tokens/{address}/top_holders: who holds more
  of the largest position and would reach the exit first

The exit estimate treats a token's combined liquidity as one 50/50
constant-product pool. Concentrated-liquidity pools are usually deeper near
the price than raw reserves suggest, so read it as a conservative estimate,
not a quote.

Needs an API key on a plan that includes the wallet and holder endpoints:

    COINGECKO_PRO_API_KEY=... python examples/solana_exit_value.py <wallet>
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass

from coingecko_sdk import Coingecko

SWAP_FEE = 0.003


def exit_usd(value_usd: float, reserve_usd: float) -> float:
    """USD received for selling `value_usd` into a 50/50 x*y=k pool holding `reserve_usd`."""
    if reserve_usd <= 0:
        return 0.0
    side = reserve_usd / 2
    return side * value_usd / (side + value_usd) * (1 - SWAP_FEE)


def tier(loss_share: float) -> str:
    if loss_share < 0.05:
        return "liquid"
    if loss_share < 0.5:
        return "thin"
    return "trapped"


def usd(n: float) -> str:
    return f"${n:,.0f}"


@dataclass
class Position:
    symbol: str
    address: str
    value: float
    reserve: float
    exit: float


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Usage: python examples/solana_exit_value.py <solana-wallet-address>")
    wallet = sys.argv[1]

    client = Coingecko(
        pro_api_key=os.environ.get("COINGECKO_PRO_API_KEY"),
        environment="pro",
    )

    balances = client.onchain.wallets.balances.get(
        wallet,
        networks="solana",
        sort="value_usd_desc",
        value_usd_min=1,
    )

    positions: list[Position] = []
    for b in balances.data.attributes.balances:
        value = float(b.value_usd or 0)
        reserve = float(b.total_reserve_in_usd or 0)
        if value > 0:
            positions.append(Position(b.symbol, b.address, value, reserve, exit_usd(value, reserve)))

    shown = sum(p.value for p in positions)
    fetched = sum(p.exit for p in positions)

    print(f"Wallet {wallet}\n")
    print("Token        Shown          Liquidity      If sold now    Loss   Tier")
    for p in positions[:15]:
        loss = 1 - p.exit / p.value
        print(
            f"{p.symbol[:10]:<10} {usd(p.value):>13} {usd(p.reserve):>14} "
            f"{usd(p.exit):>14} {loss * 100:>5.1f}%  {tier(loss)}"
        )
    if shown > 0:
        print(f"\nShown {usd(shown)}, fetched if sold now {usd(fetched)} (-{(1 - fetched / shown) * 100:.1f}%)")

    # Exit queue: holders of the largest position who hold more than this wallet
    # can sell first and drain the pool before you get there.
    if not positions:
        return
    largest = positions[0]
    holders = client.onchain.networks.tokens.top_holders.get(largest.address, network="solana")
    ahead = [h for h in holders.data.attributes.holders if h.address != wallet and float(h.value) > largest.value]
    ahead_usd = sum(float(h.value) for h in ahead)

    # Bigger holders sell into the pool first; this wallet sells into what's left.
    # Measured at today's price: the pool starts with `side` USD of each asset.
    # After the queue sells `ahead_usd` of tokens, the token side is side + ahead_usd
    # and the USD side is side**2 / (side + ahead_usd).
    side = largest.reserve / 2
    usd_left = side * side / (side + ahead_usd) if side > 0 else 0.0
    after_queue = usd_left * largest.value / (side + ahead_usd + largest.value) * (1 - SWAP_FEE)

    print(f"\nExit queue for {largest.symbol}: {len(ahead)} top holders hold more than this wallet.")
    print(f"If they sell first, this position fetches {usd(after_queue)} of its {usd(largest.value)} shown value.")


if __name__ == "__main__":
    main()
