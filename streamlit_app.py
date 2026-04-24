import streamlit as st
import json
import os
from datetime import date

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research Paper Tracker",
    page_icon="📚",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Background */
.stApp {
    background-color: #0f0f14;
    color: #e8e6e0;
}

/* Title */
h1 {
    font-family: 'Playfair Display', serif !important;
    font-size: 2.6rem !important;
    color: #f0ebe0 !important;
    letter-spacing: -0.5px;
    margin-bottom: 0 !important;
}

h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #f0ebe0 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #15151d !important;
    border-right: 1px solid #2a2a38;
}

/* Cards */
.paper-card {
    background: #1a1a24;
    border: 1px solid #2a2a38;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    transition: border-color 0.2s;
}
.paper-card:hover {
    border-color: #c9a96e;
}
.paper-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    color: #f0ebe0;
    margin-bottom: 6px;
}
.paper-meta {
    font-size: 0.82rem;
    color: #888;
    margin-bottom: 10px;
}
.paper-link a {
    color: #c9a96e;
    text-decoration: none;
    font-size: 0.85rem;
}
.paper-link a:hover {
    text-decoration: underline;
}
.tag {
    display: inline-block;
    background: #252535;
    border: 1px solid #3a3a50;
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 0.75rem;
    color: #aaa;
    margin-right: 6px;
    margin-top: 6px;
}
.tag-gold {
    border-color: #c9a96e44;
    color: #c9a96e;
    background: #c9a96e11;
}
.status-badge {
    display: inline-block;
    border-radius: 20px;
    padding: 2px 12px;
    font-size: 0.75rem;
    font-weight: 500;
    margin-left: 8px;
}
.status-read     { background:#1d3a2a; color:#5ecb8a; border:1px solid #2e6644; }
.status-reading  { background:#2a2510; color:#d4a84b; border:1px solid #6e5120; }
.status-unread   { background:#1f1f2e; color:#7878aa; border:1px solid #3a3a5a; }

/* Inputs */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div {
    background-color: #1a1a24 !important;
    border: 1px solid #2a2a38 !important;
    color: #e8e6e0 !important;
    border-radius: 8px !important;
}

/* Buttons */
.stButton > button {
    background: #c9a96e !important;
    color: #0f0f14 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    padding: 0.4rem 1.2rem !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover {
    opacity: 0.85 !important;
}

/* Divider accent */
.accent-line {
    height: 2px;
    background: linear-gradient(90deg, #c9a96e, transparent);
    margin: 4px 0 24px 0;
    border-radius: 2px;
}

/* Stats row */
.stat-box {
    background: #1a1a24;
    border: 1px solid #2a2a38;
    border-radius: 10px;
    padding: 16px 20px;
    text-align: center;
}
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    color: #c9a96e;
}
.stat-label {
    font-size: 0.78rem;
    color: #888;
    margin-top: 2px;
}

/* Search */
div[data-testid="stTextInput"] input::placeholder { color: #555 !important; }
</style>
""", unsafe_allow_html=True)

# ── Data persistence ──────────────────────────────────────────────────────────
DATA_FILE = "papers.json"

def load_papers():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_papers(papers):
    with open(DATA_FILE, "w") as f:
        json.dump(papers, f, indent=2)

if "papers" not in st.session_state:
    st.session_state.papers = load_papers()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>📚 Research Paper Tracker</h1>", unsafe_allow_html=True)
st.markdown("<div class='accent-line'></div>", unsafe_allow_html=True)

# ── Stats row ─────────────────────────────────────────────────────────────────
papers = st.session_state.papers
total   = len(papers)
read    = sum(1 for p in papers if p.get("status") == "Read")
reading = sum(1 for p in papers if p.get("status") == "Reading")
unread  = sum(1 for p in papers if p.get("status") == "Unread")

c1, c2, c3, c4 = st.columns(4)
for col, num, label in zip(
    [c1, c2, c3, c4],
    [total, read, reading, unread],
    ["Total Papers", "Read", "Reading", "Unread"],
):
    col.markdown(
        f"<div class='stat-box'><div class='stat-num'>{num}</div>"
        f"<div class='stat-label'>{label}</div></div>",
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ── Sidebar – Add paper ───────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<h2 style='font-size:1.3rem;margin-bottom:4px'>➕ Add Paper</h2>", unsafe_allow_html=True)
    st.markdown("<div class='accent-line'></div>", unsafe_allow_html=True)

    title   = st.text_input("Title *", placeholder="e.g. Attention Is All You Need")
    authors = st.text_input("Authors", placeholder="e.g. Vaswani et al.")
    url     = st.text_input("URL / DOI *", placeholder="https://arxiv.org/abs/...")
    year    = st.text_input("Year", placeholder="2024")
    venue   = st.text_input("Venue / Journal", placeholder="e.g. NeurIPS 2024")
    tags_raw = st.text_input("Tags (comma-separated)", placeholder="NLP, transformers")
    status  = st.selectbox("Status", ["Unread", "Reading", "Read"])
    notes   = st.text_area("Notes", placeholder="Key takeaways, ideas…", height=100)

    if st.button("Add Paper", use_container_width=True):
        if not title.strip():
            st.error("Title is required.")
        elif not url.strip():
            st.error("URL / DOI is required.")
        else:
            paper = {
                "id":      len(papers),
                "title":   title.strip(),
                "authors": authors.strip(),
                "url":     url.strip(),
                "year":    year.strip(),
                "venue":   venue.strip(),
                "tags":    [t.strip() for t in tags_raw.split(",") if t.strip()],
                "status":  status,
                "notes":   notes.strip(),
                "added":   str(date.today()),
            }
            st.session_state.papers.append(paper)
            save_papers(st.session_state.papers)
            st.success("Paper added!")
            st.rerun()

# ── Main – Filters + List ─────────────────────────────────────────────────────
col_search, col_status, col_sort = st.columns([3, 2, 2])

with col_search:
    search = st.text_input("🔍 Search", placeholder="Title, author, tag…", label_visibility="collapsed")

with col_status:
    filter_status = st.selectbox("Status filter", ["All", "Read", "Reading", "Unread"], label_visibility="collapsed")

with col_sort:
    sort_by = st.selectbox("Sort by", ["Date Added (newest)", "Date Added (oldest)", "Title A–Z", "Year"], label_visibility="collapsed")

st.markdown("---")

# Filter
filtered = list(st.session_state.papers)

if search:
    q = search.lower()
    filtered = [
        p for p in filtered
        if q in p["title"].lower()
        or q in p.get("authors", "").lower()
        or any(q in t.lower() for t in p.get("tags", []))
    ]

if filter_status != "All":
    filtered = [p for p in filtered if p.get("status") == filter_status]

# Sort
if sort_by == "Date Added (newest)":
    filtered = list(reversed(filtered))
elif sort_by == "Title A–Z":
    filtered = sorted(filtered, key=lambda p: p["title"].lower())
elif sort_by == "Year":
    filtered = sorted(filtered, key=lambda p: p.get("year", "0000"), reverse=True)

# Render cards
if not filtered:
    st.markdown(
        "<div style='text-align:center;color:#555;padding:60px 0;font-size:1.1rem'>"
        "No papers found. Add one from the sidebar! 📄</div>",
        unsafe_allow_html=True,
    )
else:
    for i, paper in enumerate(filtered):
        status_cls = {"Read": "status-read", "Reading": "status-reading", "Unread": "status-unread"}.get(paper.get("status", "Unread"), "status-unread")
        tags_html  = "".join(f"<span class='tag'>{t}</span>" for t in paper.get("tags", []))
        year_str   = f" · {paper['year']}" if paper.get("year") else ""
        venue_str  = f" · {paper['venue']}" if paper.get("venue") else ""
        notes_html = (
            f"<div style='font-size:0.82rem;color:#777;margin-top:10px;border-left:2px solid #2a2a38;"
            f"padding-left:10px'>{paper['notes']}</div>"
            if paper.get("notes") else ""
        )

        st.markdown(f"""
        <div class='paper-card'>
            <div class='paper-title'>
                {paper['title']}
                <span class='status-badge {status_cls}'>{paper.get('status','Unread')}</span>
            </div>
            <div class='paper-meta'>
                {paper.get('authors','Unknown') or 'Unknown'}{year_str}{venue_str}
                &nbsp;·&nbsp; Added {paper.get('added','')}
            </div>
            <div class='paper-link'><a href='{paper['url']}' target='_blank'>🔗 {paper['url']}</a></div>
            <div>{tags_html}</div>
            {notes_html}
        </div>
        """, unsafe_allow_html=True)

        with st.expander("", expanded=False):
            st.markdown("**Edit / Delete this paper**")
            new_status = st.selectbox("Status", ["Unread", "Reading", "Read"],
                                       index=["Unread","Reading","Read"].index(paper.get("status","Unread")),
                                       key=f"status_{paper['id']}_{i}")
            new_notes  = st.text_area("Notes", value=paper.get("notes",""), key=f"notes_{paper['id']}_{i}")

            ec, dc = st.columns(2)
            with ec:
                if st.button("Save", key=f"save_{paper['id']}_{i}"):
                    # find original index
                    orig_idx = next((j for j, p in enumerate(st.session_state.papers) if p["id"] == paper["id"]), None)
                    if orig_idx is not None:
                        st.session_state.papers[orig_idx]["status"] = new_status
                        st.session_state.papers[orig_idx]["notes"]  = new_notes
                        save_papers(st.session_state.papers)
                        st.success("Saved!")
                        st.rerun()
            with dc:
                if st.button("🗑 Delete", key=f"del_{paper['id']}_{i}"):
                    orig_idx = next((j for j, p in enumerate(st.session_state.papers) if p["id"] == paper["id"]), None)
                    if orig_idx is not None:
                        st.session_state.papers.pop(orig_idx)
                        save_papers(st.session_state.papers)
                        st.rerun()
