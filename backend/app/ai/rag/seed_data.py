"""
Seed content for the knowledge base. Every article is written in original, plain-English
wording rather than reproduced from the Income Tax Act or any external source — this is
explainer content, not a copy of statutory text. Section references are cited for
attribution, matching how the chat assistant is instructed to answer.
"""

SEED_ARTICLES = [
    {
        "title": "Section 80C: Common tax-saving investments",
        "category": "act_section",
        "section_reference": "Section 80C",
        "tags": ["80c", "deductions", "old regime", "ppf", "elss"],
        "content": (
            "Section 80C lets individuals deduct up to ₹1,50,000 per year from taxable income, but only "
            "under the old tax regime. Common qualifying investments include PPF (Public Provident Fund), "
            "ELSS mutual funds, EPF contributions, life insurance premiums, five-year tax-saving fixed "
            "deposits, NSC, and principal repayment on a home loan. The ₹1.5L cap is combined across all "
            "of these — you can't claim ₹1.5L per instrument. ELSS has the shortest lock-in among these "
            "options at 3 years, which is why it's popular for taxpayers who also want market exposure."
        ),
    },
    {
        "title": "Section 80D: Health insurance premium deduction",
        "category": "act_section",
        "section_reference": "Section 80D",
        "tags": ["80d", "health insurance", "deductions", "old regime"],
        "content": (
            "Section 80D allows a deduction for health insurance premiums, separate from the 80C limit. "
            "You can claim up to ₹25,000 for premiums paid for yourself, spouse, and dependent children — "
            "this rises to ₹50,000 if you or your spouse is a senior citizen (60+). An additional deduction "
            "of up to ₹25,000 (₹50,000 if senior citizen) is available for premiums paid for parents, "
            "regardless of whether they're your dependents. So a taxpayer with senior citizen parents can "
            "claim up to ₹1,00,000 total under 80D. Preventive health check-ups up to ₹5,000 are included "
            "within these limits, not in addition to them. This deduction is only available under the old regime."
        ),
    },
    {
        "title": "HRA exemption: How it's calculated",
        "category": "act_section",
        "section_reference": "Section 10(13A)",
        "tags": ["hra", "house rent allowance", "old regime", "salary"],
        "content": (
            "House Rent Allowance exemption is calculated as the LEAST of three amounts: (1) the actual "
            "HRA received from your employer, (2) rent paid minus 10% of basic salary, and (3) 50% of "
            "basic salary if you live in a metro city (Delhi, Mumbai, Kolkata, Chennai) or 40% for other "
            "cities. Only the smallest of these three is exempt from tax — the rest of your HRA is taxed "
            "as salary. You need rent receipts (and your landlord's PAN if annual rent exceeds ₹1,00,000) "
            "to claim this. HRA exemption is only available under the old regime, and only if you actually "
            "pay rent — you can't claim it if you own the home you live in."
        ),
    },
    {
        "title": "Section 87A rebate: Who pays zero tax",
        "category": "act_section",
        "section_reference": "Section 87A",
        "tags": ["87a", "rebate", "new regime", "old regime"],
        "content": (
            "Section 87A gives a rebate that can bring your tax liability to zero if your taxable income "
            "is below a threshold. Under the new regime, the threshold is ₹12,00,000 (rebate up to "
            "₹60,000) — with marginal relief extending zero or reduced tax slightly above that point. "
            "Under the old regime, the threshold is ₹5,00,000 (rebate up to ₹12,500). This rebate applies "
            "to your tax liability, not your income directly — so someone earning exactly ₹12L under the "
            "new regime effectively pays no income tax, but someone earning ₹12.5L pays tax only on the "
            "portion that exceeds what marginal relief protects, not the full slab-computed amount."
        ),
    },
    {
        "title": "Home loan interest: Section 24(b) deduction",
        "category": "act_section",
        "section_reference": "Section 24(b)",
        "tags": ["home loan", "interest", "24b", "old regime"],
        "content": (
            "Interest paid on a home loan for a self-occupied property is deductible up to ₹2,00,000 per "
            "year under Section 24(b), available only in the old regime. If the property is let out "
            "(rented), there's no upper cap on the interest deduction, though the resulting loss that can "
            "be set off against other income in a year is capped at ₹2,00,000, with the remainder carried "
            "forward. This deduction is separate from the principal repayment claimed under Section 80C — "
            "interest and principal are treated differently."
        ),
    },
    {
        "title": "Section 80E: Education loan interest deduction",
        "category": "act_section",
        "section_reference": "Section 80E",
        "tags": ["80e", "education loan", "old regime"],
        "content": (
            "Section 80E allows a deduction for interest paid on an education loan taken for higher "
            "studies — for yourself, your spouse, your children, or a student you're a legal guardian for. "
            "Unlike most deductions, there's no upper limit on the amount you can claim — the entire "
            "interest paid in a year is deductible. However, only interest qualifies, not principal "
            "repayment. The deduction is available for up to 8 years starting from the year you begin "
            "repaying the loan, or until the interest is fully repaid, whichever is earlier. This is old "
            "regime only."
        ),
    },
    {
        "title": "Capital gains tax on equity: STCG vs LTCG",
        "category": "act_section",
        "section_reference": "Sections 111A & 112A",
        "tags": ["capital gains", "stcg", "ltcg", "equity", "stocks"],
        "content": (
            "Gains from listed equity shares and equity mutual funds are taxed based on holding period. "
            "If you sell within 12 months, it's short-term capital gain (STCG), taxed at a flat 20% under "
            "Section 111A. If held longer than 12 months, it's long-term capital gain (LTCG), taxed at "
            "12.5% under Section 112A — but the first ₹1,25,000 of LTCG in a financial year is exempt. "
            "These rates apply regardless of which tax regime (old or new) you choose, since capital gains "
            "are taxed separately from your slab-rate income. Other asset classes — debt mutual funds, "
            "property, gold — follow different holding-period thresholds and rates not covered here."
        ),
    },
    {
        "title": "Old regime vs. new regime: How to choose",
        "category": "faq",
        "section_reference": None,
        "tags": ["regime", "comparison", "old vs new"],
        "content": (
            "The new regime has lower slab rates and a higher rebate threshold (₹12L) but disallows most "
            "deductions — no 80C, 80D, or HRA. The old regime has higher slab rates but lets you reduce "
            "taxable income through those deductions. As a rule of thumb: if your eligible deductions "
            "(80C + 80D + HRA + home loan interest, etc.) add up to a large fraction of your income — "
            "commonly cited as roughly ₹3.5–4L or more for many salary levels — the old regime often wins. "
            "If you have few investments or don't pay rent, the new regime is usually better. The only way "
            "to know for certain is to compute both for your actual numbers, which is exactly what the Tax "
            "Calculator does."
        ),
    },
    {
        "title": "ITR filing deadlines and what happens if you miss one",
        "category": "faq",
        "section_reference": None,
        "tags": ["itr", "deadline", "filing", "compliance"],
        "content": (
            "For most individual taxpayers not subject to audit, the ITR filing deadline is July 31st "
            "following the end of the financial year. Missing this deadline doesn't mean you can't file — "
            "you can still file a 'belated return' by December 31st of the same assessment year, but you "
            "may owe a late fee under Section 234F (up to ₹5,000, or ₹1,000 if total income is under ₹5L) "
            "plus interest on any unpaid tax. Filing late also means you can't carry forward certain "
            "losses (like capital losses) to offset future gains. If you're due a refund, filing late "
            "doesn't forfeit it, but it does delay when you receive it."
        ),
    },
    {
        "title": "Advance tax: Who needs to pay it and when",
        "category": "faq",
        "section_reference": None,
        "tags": ["advance tax", "installments", "compliance"],
        "content": (
            "If your total tax liability for the year (after TDS) exceeds ₹10,000, you're required to pay "
            "advance tax in installments rather than as a lump sum at filing time. For most taxpayers, "
            "this is paid in four installments: 15% by June 15th, 45% cumulative by September 15th, 75% "
            "cumulative by December 15th, and 100% by March 15th. Salaried employees usually don't need "
            "to worry about this since TDS on salary typically covers their liability — advance tax "
            "matters most for freelancers, business owners, and anyone with significant capital gains or "
            "rental income where no TDS is deducted upfront."
        ),
    },
    {
        "title": "TDS on salary: How your employer calculates it",
        "category": "faq",
        "section_reference": "Section 192",
        "tags": ["tds", "salary", "employer"],
        "content": (
            "Your employer estimates your total annual tax liability at the start of the financial year "
            "based on your declared salary structure and the deductions you claim (by submitting "
            "investment declarations, typically each January-March), then deducts that liability evenly "
            "as TDS from each month's salary under Section 192. If you don't declare investments or your "
            "actual investments differ from what you declared, your final tax liability at filing time "
            "may differ from the TDS already deducted — resulting in either a refund or additional tax "
            "payable. This is why it's worth reviewing your Form 16 against your actual eligible "
            "deductions each year."
        ),
    },
    {
        "title": "Understanding your AIS and TIS",
        "category": "faq",
        "section_reference": None,
        "tags": ["ais", "tis", "annual information statement"],
        "content": (
            "The Annual Information Statement (AIS) is a comprehensive record the tax department maintains "
            "of your financial transactions — salary, interest income, dividends, mutual fund transactions, "
            "property purchases, and more — reported to them by banks, employers, and other institutions. "
            "The Taxpayer Information Summary (TIS) is a simplified, category-wise summary derived from the "
            "AIS, meant to make it easier to see totals at a glance. Before filing your return, it's worth "
            "cross-checking both against your own records — if the AIS shows income you believe is "
            "incorrect, you can submit feedback through the income tax portal to flag the discrepancy."
        ),
    },
]
