# app.py
# Gusto Chicken Catering Tool - Version 2.0
# Streamlit UI only. All math lives in logic.py

import streamlit as st
from logic import (
    bowls_to_cooked_pounds,
    cooked_to_raw,
    raw_to_cases,
    total_cases_needed,
)

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Gusto Catering Tool", page_icon="🍗")
st.title("🍗 Gusto Chicken Catering Tool 2.0")
st.caption("Calculate raw chicken and cases needed to fulfill all catering orders this week.")
st.divider()

# ── Section 1: Basic info ──────────────────────────────────────────────────────
st.subheader("📦 Inventory & Schedule")

day_of_week = st.selectbox(
    "Day of the week",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
)

current_cases = st.number_input(
    "Cases currently in the walk-in",
    min_value=0,
    step=1,
)

st.divider()

# ── Section 2: Catering orders ─────────────────────────────────────────────────
st.subheader("📋 Catering Orders")

catering_orders = st.number_input(
    "Number of catering orders this week (so far)",
    min_value=0,
    step=1,
)

# Collect each order's details
pan_orders = []    # list of cooked pounds (float)
bowl_orders = []   # list of bowl counts (int)

if catering_orders > 0:
    st.write("")
    for i in range(int(catering_orders)):
        st.markdown(f"**Order #{i + 1}**")

        order_type = st.selectbox(
            "Order type",
            ["Pan (weighted — enter cooked lbs)", "Bowls (per person — enter headcount)"],
            key=f"order_type_{i}",
        )

        if order_type == "Pan (weighted — enter cooked lbs)":
            pounds = st.number_input(
                f"Cooked pounds needed for order #{i + 1} 🍗  (round up)",
                min_value=0,
                step=1,
                key=f"pounds_{i}",
            )
            pan_orders.append(float(pounds))
        else:
            bowls = st.number_input(
                f"Number of bowls with chicken for order #{i + 1} 🍲",
                min_value=0,
                step=1,
                key=f"bowls_{i}",
            )
            bowl_orders.append(int(bowls))

        st.write("")  # spacing between orders

st.divider()

# ── Section 3: Calculate ───────────────────────────────────────────────────────
if st.button("Calculate Report 📊", type="primary"):

    # ── Input validation ───────────────────────────────────────────────────────
    errors = []

    if catering_orders == 0:
        errors.append("No catering orders entered. Add at least one order before calculating.")

    if pan_orders and all(p == 0 for p in pan_orders):
        errors.append("One or more pan orders has 0 pounds entered. Please check your inputs.")

    if bowl_orders and all(b == 0 for b in bowl_orders):
        errors.append("One or more bowl orders has 0 bowls entered. Please check your inputs.")

    if errors:
        for error in errors:
            st.error(f"⚠️ {error}")
        st.stop()

    # ── Calculations ───────────────────────────────────────────────────────────
    # Pan orders — already in cooked pounds
    pan_cooked_total = sum(pan_orders)

    # Bowl orders — convert headcount → cooked pounds
    bowl_cooked_totals = [bowls_to_cooked_pounds(b) for b in bowl_orders]
    bowl_cooked_total = sum(bowl_cooked_totals)

    # Grand total cooked pounds across all order types
    grand_total_cooked = pan_cooked_total + bowl_cooked_total
    grand_total_raw = cooked_to_raw(grand_total_cooked)
    grand_total_cases = total_cases_needed(grand_total_cooked)
    cases_to_order = max(0, round(grand_total_cases + 1) - int(current_cases))

    # ── Report ─────────────────────────────────────────────────────────────────
    st.subheader("📊 Report")

    # Inventory delivery notice
    if day_of_week in ["Monday", "Wednesday", "Friday"]:
        st.info(f"📬 New inventory is scheduled to arrive today ({day_of_week}).")
    else:
        st.warning(f"🚫 No delivery today ({day_of_week}). Plan around current stock.")

    st.write("")

    # ── Per-order breakdown ────────────────────────────────────────────────────
    if pan_orders:
        st.markdown("**Pan Orders**")
        for i, cooked_lbs in enumerate(pan_orders):
            raw_lbs = cooked_to_raw(cooked_lbs)
            cases = raw_to_cases(raw_lbs)
            case_str = "less than 1 full case" if cases < 1 else f"{round(cases, 2)} cases"
            st.write(f"Order #{i + 1}: {cooked_lbs} cooked lbs → {round(raw_lbs, 2)} raw lbs → {case_str}")

    if bowl_orders:
        st.write("")
        st.markdown("**Bowl Orders**")
        for i, num_bowls in enumerate(bowl_orders):
            cooked_lbs = bowls_to_cooked_pounds(num_bowls)
            raw_lbs = cooked_to_raw(cooked_lbs)
            cases = raw_to_cases(raw_lbs)
            case_str = "less than 1 full case" if cases < 1 else f"{round(cases, 2)} cases"
            st.write(
                f"Order #{len(pan_orders) + i + 1}: {num_bowls} bowls "
                f"→ {round(cooked_lbs, 2)} cooked lbs → {round(raw_lbs, 2)} raw lbs → {case_str}"
            )

    st.divider()

    # ── Summary totals ─────────────────────────────────────────────────────────
    st.markdown("**Totals**")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Cooked Lbs Needed", f"{round(grand_total_cooked, 2)} lbs")
    col2.metric("Total Raw Lbs Needed", f"{round(grand_total_raw, 2)} lbs")
    col3.metric("Total Cases Needed", f"{round(grand_total_cases, 2)}")

    st.write("")
    col4, col5 = st.columns(2)
    col4.metric("Cases Currently in Walk-in", int(current_cases))
    col5.metric("Cases to Order", cases_to_order)

    st.write("")

    if cases_to_order <= 0:
        st.success("✅ Current inventory is enough to cover all catering orders this week.")
    else:
        st.success(f"✅ Order {cases_to_order} case(s) of chicken to cover this week's catering orders. (Includes +1 case buffer)")