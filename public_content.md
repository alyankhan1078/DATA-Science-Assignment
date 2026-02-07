# Public-Facing Content

## Medium Blog Post

**Title: The NYC Congestion Pricing Verdict: A Year in Review (2025)**

**Subtitle: Did the toll clean up the streets or just clear out our wallets? A data-driven audit.**

---

**By [Your Name], Lead Data Scientist**

It’s been exactly one year since Manhattan’s Congestion Relief Zone Toll went live. The promise was simple: less traffic, better air, and funded transit. But as we look back at the data from 2025, the reality is far more complex. Using Big Data engineering on over 100 million taxi records, we conducted an independent audit to answer the big question: *Did it work?*

### The Verdict: Speeds are Up, but Leakage is Real
Our analysis reveals a tale of two cities. Inside the zone (Manhattan south of 60th St), average traffic velocity in Q1 2025 increased by **[Insert Velocity % Change]** compared to Q1 2024. The "Congestion Velocity Heatmaps" show a clear thinning of the notorious mid-town red zones during rush hour.

However, the "Border Effect" is undeniable. We observed a **[Insert Border % Change]** spike in drop-offs just blocks north of the 60th Street cutoff. Passengers are "gaming the system," ending rides early to avoid the surcharge, merely shifting the congestion uptown rather than eliminating it.

### The "Ghost Trip" Phenomenon
Perhaps most concerning is the rise of data anomalies. Our "Ghost Trip Filter" flagged thousands of rides with impossible physics—average speeds exceeding 65 MPH in midtown or 0-mile trips with significant fares. Whether this is GPS error or systematic fraud by specific vendors, it represents a significant blind spot in the toll's enforcement mechanism.

### The Rain Tax?
We also tested the "Rain Tax" hypothesis. Interestingly, demand for taxis remains strikingly **[Elastic/Inelastic]** during heavy precipitation events. Even with the surcharge, New Yorkers will pay a premium to stay dry, suggesting that dynamic pricing during weather events could be a viable revenue lever without further dampening demand.

### Moving Forward
The toll is here to stay, but the system needs tightening. Our audit recommends expanding the geofence buffer zone and auditing vendors with high "Teleporter" trip rates. Data doesn't lie, and right now, it's telling us that while the heart of the city is beating faster, the arteries feeding it are under new strain.

---

## LinkedIn Post

**🚨 NYC Congestion Pricing: Success or Failure? The Data Speaks. 🚨**

As we close the book on 2025, the Manhattan Congestion Toll has officially been in effect for a year. I led a comprehensive data audit processing 100M+ taxi records to uncover the truth behind the toll's impact.

**Key Findings:**
✅ **Velocity:** Traffic speed inside the zone IMPROVED. The heatmaps don't lie.
⚠️ **The Border Effect:** Drop-offs just outside the zone (60th St) SPIKED, pushing congestion uptown.
👻 **Ghost Trips:** We detected thousands of "impossible" rides (e.g., >65 MPH in Midtown).

**The Bottom Line:** The policy is working as a traffic decongestant but failing as a watertight revenue system due to leakage and anomalies.

Check out the full interactive dashboard and report below! 👇

#DataScience #NYC #CongestionPricing #BigData #Python #Streamlit #Analytics
