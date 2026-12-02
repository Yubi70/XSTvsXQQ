"""Dated fund profiles and holdings snapshots, not live portfolio data."""

from dataclasses import dataclass


@dataclass(frozen=True)
class FundProfile:
    description: str
    as_of: str
    holdings: tuple[tuple[str, float], ...]
    source: str


PROFILES = {
    "XST.TO": FundProfile(
        "iShares Canadian consumer staples equity ETF, focused on companies such as grocers and food producers.",
        "2026-11-27",
        (("Loblaw", 26.57), ("Alimentation Couche-Tard", 23.89), ("Metro", 15.73),
         ("George Weston", 14.00), ("Saputo", 8.10)),
        "https://stockanalysis.com/quote/tsx/XST/holdings/",
    ),
    "XUT.TO": FundProfile(
        "iShares Canadian utilities equity ETF, focused on electricity, gas and infrastructure companies.",
        "2026-11-27",
        (("Fortis", 22.44), ("Brookfield Infrastructure Partners", 19.52), ("Emera", 11.70),
         ("Hydro One", 9.54), ("AltaGas", 9.09)),
        "https://stockanalysis.com/quote/tsx/XUT/holdings/",
    ),
    "XDV.TO": FundProfile(
        "iShares Canadian dividend equity ETF, investing in selected dividend-paying companies.",
        "2026-11-27",
        (("Canadian Tire", 9.14), ("Royal Bank of Canada", 8.42), ("Bank of Montreal", 8.21),
         ("Toronto-Dominion Bank", 5.78), ("Bank of Nova Scotia", 5.67)),
        "https://stockanalysis.com/quote/tsx/XDV/holdings/",
    ),
    "XEI.TO": FundProfile(
        "iShares Canadian high-dividend equity ETF, with exposure across dividend-paying sectors.",
        "2026-11-27",
        (("Toronto-Dominion Bank", 5.03), ("Enbridge", 4.90), ("Suncor Energy", 4.89),
         ("Royal Bank of Canada", 4.67), ("Canadian Natural Resources", 4.66)),
        "https://stockanalysis.com/quote/tsx/XEI/holdings/",
    ),
    "XIC.TO": FundProfile(
        "iShares broad Canadian equity index ETF, tracking the S&P/TSX Capped Composite Index.",
        "2026-11-27",
        (("Royal Bank of Canada", 7.48), ("Toronto-Dominion Bank", 5.50), ("Shopify", 4.94),
         ("Bank of Montreal", 3.18), ("Enbridge", 2.99)),
        "https://stockanalysis.com/quote/tsx/XIC/holdings/",
    ),
    "RBNK.TO": FundProfile(
        "RBC Canadian bank equity ETF, tracking an index of large Canadian banks weighted by dividend yield.",
        "2026-10-31",
        (("Bank of Nova Scotia", 26.65), ("Bank of Montreal", 23.79), ("Toronto-Dominion Bank", 17.27),
         ("Canadian Imperial Bank of Commerce", 16.36), ("Royal Bank of Canada", 8.07)),
        "https://stockanalysis.com/quote/tsx/RBNK/holdings/",
    ),
    "VDY.TO": FundProfile(
        "Vanguard Canadian high-dividend equity ETF, tracking a dividend-yield-focused index.",
        "2026-10-31",
        (("Royal Bank of Canada", 15.35), ("Toronto-Dominion Bank", 11.07), ("Bank of Montreal", 6.53),
         ("Bank of Nova Scotia", 6.24), ("Canadian Natural Resources", 6.19)),
        "https://stockanalysis.com/quote/tsx/VDY/holdings/",
    ),
    "CDZ.TO": FundProfile(
        "iShares Canadian dividend aristocrats equity ETF, focused on companies with a record of dividend growth.",
        "2026-11-27",
        (("Mullen Group", 3.39), ("Westshore Terminals", 3.27), ("South Bow", 3.14),
         ("Gibson Energy", 2.87), ("Pembina Pipeline", 2.38)),
        "https://stockanalysis.com/quote/tsx/CDZ/holdings/",
    ),
    "FSTA": FundProfile(
        "Fidelity U.S. consumer staples equity ETF, investing in companies that sell everyday goods and services.",
        "2026-11-27",
        (("Walmart", 14.99), ("Costco", 12.35), ("Procter & Gamble", 10.02),
         ("Coca-Cola", 9.36), ("PepsiCo", 4.46)),
        "https://stockanalysis.com/etf/fsta/holdings/",
    ),
}
