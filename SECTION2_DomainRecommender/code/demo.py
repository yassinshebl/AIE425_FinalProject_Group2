import pickle
import pandas as pd
import streamlit as st

# -----------------------------
# Config
# -----------------------------
st.set_page_config(page_title="Hybrid Demo — Step 9", layout="wide")

IN_MULTI = "../results/SEC2_STEP9_MULTI_DEMO.pkl"

@st.cache_data
def load_data(path):
    with open(path, "rb") as f:
        return pickle.load(f)

data = load_data(IN_MULTI)

best_a = data["best_alpha"]
topk = data["topk"]
demo_users = data["demo_users"]
test_item = data["test_item"]          # {user: heldout_item}
titles = data["item_title"]            # {item_id: title}
hyb_out = data["hyb_out"]              # {user: [(item_id, score), ...]}

def title_of(it):
    if it is None:
        return ""
    return titles.get(int(it), "")

def find_rank(recs, item_id):
    if item_id is None:
        return None
    for r, (it, _) in enumerate(recs, start=1):
        if int(it) == int(item_id):
            return r
    return None

# -----------------------------
# CSS: cards + table vibe
# -----------------------------
st.markdown("""
<style>
/* Page background */
.main {
  background: linear-gradient(180deg, rgba(250,250,252,1) 0%, rgba(245,247,255,1) 100%);
}

/* Header badge */
.badge {
  display:inline-block;
  padding: 6px 10px;
  border-radius: 999px;
  background: rgba(99, 102, 241, 0.12);
  color: rgba(67, 56, 202, 1);
  font-weight: 600;
  font-size: 13px;
  border: 1px solid rgba(99, 102, 241, 0.18);
}

/* Card container */
.user-card {
  border-radius: 18px;
  padding: 14px 14px 12px 14px;
  border: 1px solid rgba(15, 23, 42, 0.08);
  background: rgba(255, 255, 255, 0.8);
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
  transition: transform 0.08s ease, border-color 0.08s ease;
}
.user-card:hover {
  transform: translateY(-2px);
  border-color: rgba(99, 102, 241, 0.35);
}
.user-card.selected {
  border-color: rgba(99, 102, 241, 0.65);
  box-shadow: 0 10px 28px rgba(99, 102, 241, 0.14);
}
.user-title {
  font-size: 15px;
  font-weight: 750;
  margin-bottom: 6px;
  color: rgba(15, 23, 42, 0.92);
}
.user-meta {
  font-size: 12px;
  color: rgba(100, 116, 139, 1);
  margin-bottom: 10px;
}
.user-pill {
  display:inline-block;
  padding: 4px 8px;
  border-radius: 999px;
  font-size: 12px;
  border: 1px solid rgba(15, 23, 42, 0.08);
  background: rgba(248, 250, 252, 0.9);
  color: rgba(30, 41, 59, 0.9);
}

/* Make Streamlit buttons look like "card click" */
div.stButton > button {
  width: 100%;
  border-radius: 14px;
  border: 0px;
  padding: 10px 12px;
  background: rgba(99, 102, 241, 0.12);
  color: rgba(67, 56, 202, 1);
  font-weight: 700;
}
div.stButton > button:hover {
  background: rgba(99, 102, 241, 0.18);
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("## Step 9 — Hybrid Demo")
st.markdown(f"<span class='badge'>Best α = {best_a} • Top-{topk} • Loaded (no recomputation)</span>", unsafe_allow_html=True)
st.write("Pick a user card to view their held-out paper and Top-N hybrid recommendations.")

# -----------------------------
# State: selected user
# -----------------------------
if "selected_user" not in st.session_state:
    st.session_state.selected_user = demo_users[0] if len(demo_users) else None

# -----------------------------
# User cards
# -----------------------------
st.markdown("### Users")
cols = st.columns(5)  # 5 cards per row
for idx, u in enumerate(demo_users):
    col = cols[idx % 5]
    held = test_item.get(u, None)
    recs = hyb_out.get(u, [])
    held_rank = find_rank(recs[:topk], held)
    status = "✅ Hit" if held_rank is not None else "❌ Miss"
    status_text = f"{status} (held-out rank: {held_rank})" if held_rank is not None else f"{status} (not in Top-{topk})"

    selected = (u == st.session_state.selected_user)

    with col:
        st.markdown(
            f"""
            <div class="user-card {'selected' if selected else ''}">
              <div class="user-title">User {u}</div>
              <div class="user-meta">Held-out: {held}</div>
              <span class="user-pill">{status_text}</span>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("View", key=f"view_{u}"):
            st.session_state.selected_user = u

st.divider()

# -----------------------------
# Details panel
# -----------------------------
u = st.session_state.selected_user
if u is None:
    st.warning("No demo users found in the saved multi-demo file.")
    st.stop()

held = test_item.get(u, None)
recs = hyb_out.get(u, [])[:topk]
held_rank = find_rank(recs, held)

left, right = st.columns([1.15, 1.85])

with left:
    st.markdown("### Selected user")
    st.markdown(f"**User ID:** `{u}`")
    st.markdown(f"**Held-out item:** `{held}`")
    st.markdown(f"**Held-out title:** {title_of(held)[:200]}")
    if held_rank is None:
        st.error(f"Held-out is not in Top-{topk}.")
    else:
        st.success(f"Held-out appears at rank #{held_rank} ✅")

with right:
    st.markdown("### Hybrid recommendations")

    # Convert scores to "percent" for presentation:
    # percent = score / max_score_in_topk * 100
    # (This is a display percent, not probability.)
    if len(recs) == 0:
        st.info("No recommendations found for this user in the saved file.")
    else:
        max_sc = max(float(sc) for (_, sc) in recs)
        if max_sc == 0.0:
            max_sc = 1.0

        rows = []
        for r, (it, sc) in enumerate(recs, start=1):
            pct = (float(sc) / max_sc) * 100.0
            title = title_of(it)
            rows.append({
                "rank": r,
                "id": int(it),
                "title": title,
                "percent": round(pct, 1)
            })

        df = pd.DataFrame(rows, columns=["rank", "id", "title", "percent"])

        # Optional: highlight held-out row
        def highlight_heldout(row):
            if held is not None and int(row["id"]) == int(held):
                return ["background-color: rgba(34,197,94,0.18)"] * len(row)
            return [""] * len(row)

        st.dataframe(
            df.style.apply(highlight_heldout, axis=1),
            use_container_width=True,
            hide_index=True
        )

        st.caption("Percent is a *relative score* within this Top-10 (max item = 100%).")

# -----------------------------
# Footer
# -----------------------------
st.markdown("—")
st.caption("This UI loads saved results from Step 9 (no TF-IDF, no kNN rebuild, no validation loop).")