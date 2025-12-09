import streamlit as st

# --------------------
# BASIC PAGE CONFIG
# --------------------
st.set_page_config(
    page_title="NYC Fractional Head of Data",
    page_icon="📊",
    layout="wide"
)

# --------------------
# HERO SECTION
# --------------------
st.title("Get Clear, Trustworthy Numbers — Without Hiring a Full Data Team")

st.markdown(
    """
I help NYC founders turn messy product, revenue, and ops data into **decision-ready dashboards in under 4 weeks** — so you can make confident calls, defend your story to investors, and stop flying blind.
"""
)

col_hero1, col_hero2 = st.columns([1, 1])

with col_hero1:
    st.markdown(
        """
[📅 Book a 20-min intro call](https://calendly.com/ellenyyu "Calendly")  
"""
    )

with col_hero2:
    st.markdown(
        """
[📄 See sample 4-week pilot](https://your-sample-pilot-link.com "Sample Pilot")
"""
    )

st.caption("Based in New York City & available for in-person working sessions.")

st.markdown("---")

# --------------------
# WHO I WORK WITH
# --------------------
st.header("Who I Work With")

st.markdown(
    """
I partner with **early-stage NYC startups (seed to Series A)** who:

- Have data in tools like Stripe, HubSpot, Postgres, or a custom app  
- Don’t fully trust their current numbers  
- Need clear, simple metrics for product, growth, and fundraising  
- Aren’t ready to hire a full-time Head of Data  
"""
)

st.markdown("---")

# --------------------
# PROBLEMS I SOLVE
# --------------------
st.header("Problems I Solve")

st.markdown(
    """
If this sounds familiar, I can help:

- “Every dashboard says something different.”  
- “We can’t agree on what ‘active user’, ‘MRR’, or ‘churn’ means.”  
- “Our investor updates are mostly vibes and screenshots.”  
- “Engineers are too busy shipping to deal with data.”  

**My job:** Turn that chaos into **one set of trusted numbers** everyone can use.
"""
)

st.markdown("---")

# --------------------
# WHAT I ACTUALLY DO
# --------------------
st.header("What I Actually Do (Plain English)")

st.markdown(
    """
In practice, I:

- Decide **which metrics actually matter** for your stage  
- Pull data from your core systems into a **simple analytics layer**  
- Clean and normalize the data so numbers **match reality**  
- Build **2–3 decision-ready dashboards** for founders and your team  
- Document definitions so **everyone speaks the same language**  

No AI-for-the-sake-of-AI. Just the **minimum analytics that lets you move faster**.
"""
)

st.markdown("---")

# --------------------
# 4-WEEK PILOT
# --------------------
st.header("4-Week Pilot: Decision-Ready in a Month")

st.markdown("A time-boxed engagement to get you from “we think” to “we know”.")

col_w1, col_w2 = st.columns(2)

with col_w1:
    st.subheader("Week 1 – Diagnose & Define")
    st.markdown(
        """
- Quick interviews with founder + 1–2 key team members  
- Map your existing data sources and KPIs  
- Agree on 5–10 core metrics and definitions  
"""
    )

    st.subheader("Week 2 – Connect & Clean")
    st.markdown(
        """
- Connect to app / billing / CRM data (read-only)  
- Build a simple data model (tables/views)  
- Fix the most painful inconsistencies  
"""
    )

with col_w2:
    st.subheader("Week 3 – Build Dashboards")
    st.markdown(
        """
- 2–3 focused dashboards (e.g., **Growth**, **Revenue**, **Product Usage**)  
- Iterate with you in plain English: “Is this what you need to see?”  
"""
    )

    st.subheader("Week 4 – Hand-off & Next Steps")
    st.markdown(
        """
- Walkthrough with recording  
- Documentation of metrics and data model  
- Clear options: **continue fractional** or **hand off to your team**  
"""
    )

st.markdown("**Typical pilot fee:** _[Insert range, e.g., $8k–$15k depending on scope]_")

st.markdown("---")

# --------------------
# FRACTIONAL HEAD OF DATA
# --------------------
st.header("Fractional Head of Data (Ongoing)")

st.markdown(
    """
If the pilot works and you want ongoing help:

I act as your **part-time Head of Data** — owning analytics and data direction without you hiring a full-time lead.

**What that looks like:**

- Prioritize what to track and build next  
- Maintain and evolve the data model  
- Support investor updates with real numbers  
- Partner with product/growth to test and measure experiments  
- Prepare for a future full-time hire (so they don’t inherit a mess)  

**Typical structure:** 1–3 days/week equivalent, **monthly retainer**, optional small equity component if we’re long-term aligned.
"""
)

st.markdown("---")

# --------------------
# WHY ME
# --------------------
st.header("Why Work With Me")

st.markdown(
    """
Adjust this to your details; example below:

- **10+ years** in analytics & data science with messy, real-world data  
- Built **dashboards, pipelines, and analytics** for decision-makers (not just demos)  
- Fluent in both **founder/ops** language and technical implementation  
- Focused on helping you **make the next right decision**, not just building cool models  

> Translation: I won’t drown you in jargon. You’ll get a small set of numbers you actually use.
"""
)

st.markdown("---")

# --------------------
# HOW TO WORK TOGETHER
# --------------------
st.header("How to Work Together")

st.subheader("Step 1 – 20-Minute Intro Call")
st.markdown(
    """
We’ll cover:

- What you’re building  
- How you’re currently using data (or not)  
- Whether a 4-week pilot makes sense  
"""
)

st.subheader("Step 2 – 4-Week Pilot")
st.markdown(
    """
Low-commitment way to get real value and see if we’re a fit.
"""
)

st.subheader("Step 3 – Decide Together")
st.markdown(
    """
- Continue as **fractional Head of Data**, or  
- Hand off clean, documented analytics to your team  
"""
)

st.markdown("---")

# --------------------
# CONTACT
# --------------------
st.header("Contact")

st.markdown(
    """
**Email:** [you@yourdomain.com](mailto:you@yourdomain.com)  
**Calendly:** [https://calendly.com/ellenyyu](https://calendly.com/ellenyyu)  
**LinkedIn:** [https://www.linkedin.com/in/your-profile](https://www.linkedin.com/in/your-profile)  
"""
)

col_c1, col_c2 = st.columns(2)

with col_c1:
    st.markdown(
        "[📅 Book a 20-min intro](https://calendly.com/ellenyyu)"
    )

with col_c2:
    st.markdown(
        "[✉️ Ask a quick question](mailto:you@yourdomain.com)"
    )
