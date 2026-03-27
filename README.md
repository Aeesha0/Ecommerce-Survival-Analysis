### E-Commerce Analysis: Beyond the Excel Charts

### How I used Statistics to challenge my own assumptions.

After a recent data challenge, I realized I was falling into the "Excel Trap"—looking at a bar chart, seeing a high number, and assuming it was a "win." This project is my deep dive into Inferential Statistics to prove whether those wins were real or just random noise.

I analyzed 3 years of transaction data (~3,500 rows) using Python. Instead of just counting sales, I ran tests to see if the patterns would actually hold up in a real business meeting.

The West Region Myth: In Excel, the West region appeared to be our clear leader in performance. However, once I ran a One-Way ANOVA, I returned a p-value of 0.77. In layman's terms, this high p-value implies that the West region isn't statistically "better" than the others; it likely just benefited from a few lucky, high-value orders that skewed the average. This taught me not to shift marketing budgets based on averages alone.

The November Dip:I noticed that profit margins dropped significantly to 14% in November 2024, which initially looked like a seasonal problem. By running a T-Test across the full three-year dataset, I discovered a p-value of 0.85. This statistical proof confirmed that the dip was a one-time fluke rather than a recurring seasonal trend, preventing us from making unnecessary changes to our holiday strategy.

Product Survival:To understand the longevity of our inventory, I mapped the catalog using a Kaplan-Meier Survival Curve. I found a 100% survival rate over 1,000+ days. This confirms that our products are "Evergreen"—they don't go out of style or stop selling, which is a huge green flag for long-term inventory stability.

The Toolkit used are:

a. Data Wrangling: Pandas (Used for cleaning and resampling the 3,500 rows into meaningful monthly trends)

b. The Stats: Scipy (Specifically for ANOVA and T-Tests to find the "Truth" behind the numbers)

c. Survival Modeling: Lifelines (Used to calculate the probability of product 'death' over time)

---


#### Product Survival Curve (Kaplan-Meier)
![Product Survival Curve](Survival_analysis_curve.png)

*The flat line at 1.0 indicates a highly stable product catalog with no observed 'churn' or 'death' over the 3-year period.*