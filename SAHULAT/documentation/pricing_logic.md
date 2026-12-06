# Pricing logic (hypothetical demo values, Rs.)
Labour = Hourly Rate × Hours × Multiplier (Basic 1.0, Medium 1.25, Complex 1.5)
Total = Labour + Travel + Extras, rounded to nearest rupee.

Travel bands (first band with max_km >= distance): 0–3 km 150 | >3–6 km 300 | >6–10 km 500 | >10 km 800.
Extras: Urgent 500, Extra Helper 600, Materials Pickup 300, Special Equipment 400, Post-work Cleanup 250.
Worked example: Plumbing, Medium, 2 h, Gulshan-e-Iqbal (3 km), Urgent → 2,000 + 150 + 500 = **Rs. 2,650**.
Cancellation: > 2 h before = 0; within 2 h = 10% of total (2,650 → 265).
