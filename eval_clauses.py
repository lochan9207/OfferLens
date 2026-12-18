from extract import find_clauses, find_amounts

# Each case: letter text, clause types that really are in it, CTC, variable pay
CASES = [
 ("Your annual CTC is Rs 4,50,000, including variable pay of Rs 50,000. Probation is 6 months. You must sign a service agreement for 2 years. If you leave earlier, you must repay Rs 1,00,000. The notice period is 90 days.",
  {"Salary","Probation","Bond","Clawback","Notice period"}, 450000, 50000),
 ("We are pleased to offer you the role of Analyst. Your CTC will be INR 6,00,000 per annum. You will serve a probation of 3 months.",
  {"Salary","Probation"}, 600000, 0),
 ("The employee shall serve a bond of 18 months from the date of joining. In case of early exit, the employee shall pay a refund of training cost of Rs 75,000.",
  {"Bond","Clawback"}, 0, 0),
 ("Either party may terminate employment by giving 60 days' notice. Your gross salary is Rs 35,000 per month.",
  {"Notice period","Salary"}, 0, 0),
 ("You shall not join any competitor for 12 months after leaving. A non-compete clause applies to all employees.",
  {"Restriction"}, 0, 0),
 ("Your fixed CTC is Rs 5,20,000 and variable pay of Rs 40,000 is paid based on performance. Joining bonus of Rs 25,000 is payable after 6 months.",
  {"Salary"}, 520000, 40000),
 ("The probation period is 6 months, extendable by the company. Notice period during probation is 15 days.",
  {"Probation","Notice period"}, 0, 0),
 ("You agree to a minimum period of service of 24 months. If you resign before this, the company will recover Rs 2,00,000 from your final settlement.",
  {"Bond","Clawback"}, 0, 0),
 ("Annual CTC: Rs 12,00,000. You must give one month's notice before resigning.",
  {"Salary","Notice period"}, 1200000, 0),
 ("Your offer includes a relocation bonus. If you leave within 1 year, you must refund the entire relocation amount.",
  {"Salary","Clawback"}, 0, 0),
 ("This letter confirms your appointment as Software Engineer. Please report on 5 January 2027 with your documents.",
  set(), 0, 0),
 ("You will be paid a CTC of Rs 3,60,000 per annum. There is no variable pay. The notice period is 30 days.",
  {"Salary","Notice period"}, 360000, 0),
 ("The company reserves the right to confirm you after probation. A service bond of 2 years applies. Breach of the bond will attract liquidated damages of Rs 1,50,000.",
  {"Probation","Bond"}, 0, 0),
 ("Your total CTC is Rs 7,50,000 including variable pay of Rs 75,000 and PF contribution.",
  {"Salary"}, 750000, 75000),
 ("You shall not solicit any client or employee of the company for 6 months after exit. A competitor clause applies.",
  {"Restriction"}, 0, 0),
 ("CTC is 8 LPA with variable pay of 1 LPA. Probation lasts 6 months.",
  {"Salary","Probation"}, 800000, 100000),
 ("The employee must serve a notice of 3 months or pay salary in lieu. The bond period is 1 year.",
  {"Notice period","Salary","Bond"}, 0, 0),
 ("Your monthly salary is Rs 28,000 and you will receive an annual bonus. Probation: 90 days.",
  {"Salary","Probation"}, 0, 0),
 ("Please note that you must repay all training costs if you leave within 12 months. The company may claw back any bonus paid.",
  {"Clawback","Salary"}, 0, 0),
 ("Working hours are 9 to 6 with a lunch break. Leave policy is as per the employee handbook.",
  set(), 0, 0),
]

tp = fp = fn = 0
amount_ok = amount_total = 0
for i, (text, expected, ctc, var) in enumerate(CASES, 1):
    got = set(find_clauses(text))
    tp += len(got & expected); fp += len(got - expected); fn += len(expected - got)
    if got != expected:
        print(f"Case {i}: missing {sorted(expected - got)} extra {sorted(got - expected)}")
    if ctc or var:
        amount_total += 1
        a = find_amounts(text)
        if a == (ctc, var):
            amount_ok += 1
        else:
            print(f"Case {i}: amounts expected {(ctc, var)} got {a}")

p = tp / (tp + fp); r = tp / (tp + fn)
print(f"\nCases: {len(CASES)}")
print(f"Clause precision {p:.0%}, recall {r:.0%}, F1 {2*p*r/(p+r):.0%}")
print(f"CTC and variable pay read correctly: {amount_ok}/{amount_total}")