# Estimate of monthly in-hand pay. New tax regime, FY 2026-27. Not tax advice.
SLABS = [(400000, 0.00), (800000, 0.05), (1200000, 0.10),
         (1600000, 0.15), (2000000, 0.20), (2400000, 0.25), (float("inf"), 0.30)]
STANDARD_DEDUCTION = 75000
REBATE_LIMIT = 1200000  # taxable income up to this pays zero tax (Sec 87A)


def income_tax(taxable):
    if taxable <= REBATE_LIMIT:
        return 0.0
    tax, lower = 0.0, 0
    for upper, rate in SLABS:
        if taxable > lower:
            tax += (min(taxable, upper) - lower) * rate
        lower = upper
    return tax * 1.04  # 4% cess


def in_hand(ctc, variable, basic_pct=40, pf_cap=True, prof_tax_month=200, other_employer_costs=0):
    basic_year = ctc * basic_pct / 100
    pf_wage_month = min(basic_year / 12, 15000) if pf_cap else basic_year / 12
    pf_year = 0.12 * pf_wage_month * 12  # employer share = employee share
    gross_year = ctc - pf_year - other_employer_costs
    tax = income_tax(max(gross_year - STANDARD_DEDUCTION, 0))
    pt_year = prof_tax_month * 12
    take_home_year = gross_year - variable - pf_year - pt_year - tax
    return {
        "monthly_in_hand": round(take_home_year / 12),
        "annual_variable": round(variable),
        "employee_pf_year": round(pf_year),
        "income_tax_year": round(tax),
        "prof_tax_year": round(pt_year),
    }