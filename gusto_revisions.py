"""How much do Gusto's first-print small-business job numbers get revised?

Source: the public Gusto Small Business Jobs Reports (gusto.com/resources/gusto-insights),
Jan-Oct 2026 releases. Each release restates recent months; this script lines up
every vintage of every month and measures first-print vs latest revisions.
Collected by hand from the public pages on 2026-12-01 (Sara Elshamy).
"""
import pandas as pd
import matplotlib.pyplot as plt

# value of month m as stated in the release published for month r (net hires)
vintages = {
    "Jan26 rel": {"Oct25": 43900, "Nov25": 500, "Dec25": 78500, "Jan26": 37100},
    "Feb26 rel": {"Oct25": 43900, "Nov25": 500, "Dec25": 77100, "Jan26": -8200, "Feb26": 105700},
    "Mar26 rel": {"Nov25": 500, "Dec25": 77100, "Jan26": -43900, "Feb26": 92400, "Mar26": 119400},
    "Apr26 rel": {"Dec25": 77100, "Jan26": -62000, "Feb26": 82600, "Mar26": 76500, "Apr26": 60600},
    "May26 rel": {"Jan26": -62000, "Feb26": 82600, "Mar26": 76500, "Apr26": 54900, "May26": 83900},
    "Jun26 rel": {"Feb26": 61900, "Mar26": 76500, "Apr26": 54900, "May26": 60500, "Jun26": 32900},
    "Jul26 rel": {"Mar26": 76500, "Apr26": 54900, "May26": 38200, "Jun26": 40800, "Jul26": 38200},
    "Aug26 rel": {"Apr26": 54900, "May26": 38200, "Jun26": 35800, "Jul26": 42400, "Aug26": 29500},
    "Sep26 rel": {"May26": 38000, "Jun26": 36000, "Jul26": 40000, "Aug26": 19000, "Sep26": 28000},
    "Oct26 rel": {"Jun26": 36000, "Jul26": 40000, "Aug26": 25000, "Sep26": 27000, "Oct26": 38000},
}
# Dec 2025 first print from the Jan 2026 report text: "+47,900" revised to "+78,500"
first_print_extra = {"Dec25": 47900}

V = pd.DataFrame(vintages)            # rows: reference month, cols: release
order = ["Oct25","Nov25","Dec25","Jan26","Feb26","Mar26","Apr26","May26","Jun26","Jul26","Aug26","Sep26","Oct26"]
V = V.reindex(order)
first = V.apply(lambda r: r.dropna().iloc[0], axis=1)
for m, v in first_print_extra.items(): first[m] = v
latest = V.apply(lambda r: r.dropna().iloc[-1], axis=1)
n_vint = V.notna().sum(axis=1)
out = pd.DataFrame({"first_print": first, "latest": latest, "revision": latest - first, "n_releases_seen": n_vint})
out = out.loc["Dec25":"Sep26"]          # months with at least one revision
print(out.to_string())

h1 = out.loc["Jan26":"May26", "revision"]; h2 = out.loc["Jun26":"Sep26", "revision"]
print(f"\nMean revision Jan-May 2026: {h1.mean():+,.0f}   mean absolute: {h1.abs().mean():,.0f}")
print(f"Mean revision Jun-Sep 2026: {h2.mean():+,.0f}   mean absolute: {h2.abs().mean():,.0f}")
print(f"Share of Jan-May first prints revised DOWN: {(h1 < 0).mean():.0%}")

# Fair comparison: same horizon for every month = first print vs the very next release
second = V.apply(lambda r: r.dropna().iloc[1] if r.notna().sum() > 1 else float("nan"), axis=1)
second["Dec25"] = 78500   # Dec 2025 first print (+47,900) came from the Dec report; its next release (Jan 2026) said +78,500
first2 = first.copy()
one_step = (second - first2).loc["Dec25":"Sep26"]
print("\nRevision first print -> next release (same horizon for every month):")
print(one_step.map(lambda v: f"{v:+,.0f}").to_string())
print(f"Mean abs one-step revision Dec25-May26: {one_step.loc['Dec25':'May26'].abs().mean():,.0f}")
print(f"Mean abs one-step revision Jun26-Sep26: {one_step.loc['Jun26':'Sep26'].abs().mean():,.0f}")

fig, ax = plt.subplots(figsize=(8, 4))
x = range(len(out))
ax.bar([i - 0.2 for i in x], out["first_print"] / 1000, width=0.4, label="First print", color="#9ab")
ax.bar([i + 0.2 for i in x], out["latest"] / 1000, width=0.4, label="Latest estimate", color="#258")
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(list(x)); ax.set_xticklabels(out.index, rotation=0, fontsize=8)
ax.set_ylabel("Net small-business jobs (thousands)")
ax.set_title("Gusto small-business jobs: first print vs latest estimate (2026 releases)")
ax.legend(frameon=False)
fig.tight_layout(); fig.savefig("gusto_revisions.png", dpi=160)
out.to_csv("gusto_revisions.csv")
