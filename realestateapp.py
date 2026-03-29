import streamlit as st

st.set_page_config(page_title="Bucket list staycation", page_icon="🏡", layout="wide")

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #F9F6F1;
    color: #1a1a1a;
}

/* ── NAV ── */
.nav-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.2rem 2rem;
    background: #1C1C1E;
    border-radius: 16px;
    margin-bottom: 2.5rem;
}
.nav-logo {
    font-family: 'Playfair Display', serif;
    font-size: 1.7rem;
    color: #D4AF6A;
    letter-spacing: 1px;
}
.nav-links a {
    color: #ccc;
    text-decoration: none;
    margin-left: 2rem;
    font-size: 0.95rem;
    font-weight: 500;
    transition: color 0.2s;
}
.nav-links a:hover { color: #D4AF6A; }

/* ── HERO ── */
.hero {
    background: linear-gradient(135deg, #1C1C1E 0%, #2d2d2f 100%);
    border-radius: 20px;
    padding: 4rem 3rem;
    margin-bottom: 3rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 300px; height: 300px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(212,175,106,0.15), transparent 70%);
}
.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    color: #fff;
    margin-bottom: 0.5rem;
}
.hero h1 span { color: #D4AF6A; }
.hero p { color: #aaa; font-size: 1.1rem; max-width: 500px; margin: 0 auto; }

/* ── SECTION TITLE ── */
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    color: #1C1C1E;
    margin-bottom: 0.3rem;
}
.section-sub { color: #888; margin-bottom: 2rem; font-size: 0.95rem; }

/* ── HOUSE CARD ── */
.house-card {
    background: #fff;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(0,0,0,0.07);
    transition: transform 0.25s, box-shadow 0.25s;
    margin-bottom: 1.5rem;
}
.house-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 36px rgba(0,0,0,0.13);
}
.house-img {
    width: 100%;
    height: 200px;
    object-fit: cover;
    display: block;
}
.house-body { padding: 1.1rem 1.3rem 1.3rem; }
.house-badge {
    display: inline-block;
    background: #D4AF6A22;
    color: #B8902E;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 0.5rem;
}
.house-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    color: #1C1C1E;
    margin-bottom: 0.2rem;
}
.house-location { color: #999; font-size: 0.85rem; margin-bottom: 0.8rem; }
.house-price {
    font-size: 1.3rem;
    font-weight: 700;
    color: #1C1C1E;
    margin-bottom: 0.8rem;
}
.house-features { display: flex; gap: 1rem; color: #777; font-size: 0.83rem; }
.house-features span { display: flex; align-items: center; gap: 4px; }
.btn-view {
    display: inline-block;
    margin-top: 1rem;
    background: #1C1C1E;
    color: #fff;
    padding: 0.5rem 1.3rem;
    border-radius: 8px;
    font-size: 0.88rem;
    font-weight: 500;
    text-decoration: none;
    transition: background 0.2s;
    cursor: pointer;
    border: none;
}
.btn-view:hover { background: #D4AF6A; color: #1C1C1E; }

/* ── ABOUT ── */
.about-hero {
    background: linear-gradient(135deg, #1C1C1E, #2d2d2f);
    border-radius: 20px;
    padding: 3.5rem;
    color: #fff;
    margin-bottom: 2.5rem;
    text-align: center;
}
.about-hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    color: #D4AF6A;
    margin-bottom: 0.6rem;
}
.about-hero p { color: #bbb; max-width: 560px; margin: 0 auto; line-height: 1.8; }

.stat-card {
    background: #fff;
    border-radius: 14px;
    padding: 1.8rem;
    text-align: center;
    box-shadow: 0 4px 16px rgba(0,0,0,0.06);
}
.stat-number {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    color: #D4AF6A;
    font-weight: 700;
}
.stat-label { color: #888; font-size: 0.9rem; margin-top: 0.3rem; }

.team-card {
    background: #fff;
    border-radius: 14px;
    padding: 1.5rem;
    text-align: center;
    box-shadow: 0 4px 16px rgba(0,0,0,0.06);
}
.team-avatar {
    width: 72px; height: 72px;
    border-radius: 50%;
    background: linear-gradient(135deg, #D4AF6A, #B8902E);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.8rem;
    margin: 0 auto 0.8rem;
}
.team-name { font-weight: 600; font-size: 1rem; margin-bottom: 0.2rem; }
.team-role { color: #999; font-size: 0.85rem; }

/* ── FOOTER ── */
.footer {
    background: #1C1C1E;
    border-radius: 16px;
    padding: 2rem 3rem;
    text-align: center;
    color: #777;
    margin-top: 3rem;
    font-size: 0.9rem;
}
.footer span { color: #D4AF6A; }
</style>
""", unsafe_allow_html=True)

# ── DATA ────────────────────────────────────────────────────────────────────
houses = [
    {
        "name": "The Ivory Manor",
        "location": "📍 Karen, Nairobi",
        "price": "KSh 45,000,000",
        "beds": "5 Beds",
        "baths": "4 Baths",
        "sqft": "4,200 sqft",
        "badge": "For Sale",
        "img": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=600&q=80",
    },
    {
        "name": "Sunset Ridge Villa",
        "location": "📍 Runda, Nairobi",
        "price": "KSh 38,500,000",
        "beds": "4 Beds",
        "baths": "3 Baths",
        "sqft": "3,600 sqft",
        "badge": "New Listing",
        "img": "https://images.unsplash.com/photo-1605276374104-dee2a0ed3cd6?w=600&q=80",
    },
    {
        "name": "The Greens Residence",
        "location": "📍 Muthaiga, Nairobi",
        "price": "KSh 62,000,000",
        "beds": "6 Beds",
        "baths": "5 Baths",
        "sqft": "5,800 sqft",
        "badge": "Luxury",
        "img": "https://images.unsplash.com/photo-1613977257363-707ba9348227?w=600&q=80",
    },
    {
        "name": "Lakeview Cottage",
        "location": "📍 Lavington, Nairobi",
        "price": "KSh 22,000,000",
        "beds": "3 Beds",
        "baths": "2 Baths",
        "sqft": "2,100 sqft",
        "badge": "For Sale",
        "img": "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=600&q=80",
    },
    {
        "name": "Cedar Park Home",
        "location": "📍 Gigiri, Nairobi",
        "price": "KSh 31,000,000",
        "beds": "4 Beds",
        "baths": "3 Baths",
        "sqft": "3,100 sqft",
        "badge": "Price Drop",
        "img": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=600&q=80",
    },
    {
        "name": "Amber Heights Estate",
        "location": "📍 Westlands, Nairobi",
        "price": "KSh 54,000,000",
        "beds": "5 Beds",
        "baths": "4 Baths",
        "sqft": "4,750 sqft",
        "badge": "Luxury",
        "img": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=600&q=80",
    },
]

# ── NAVIGATION ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="nav-bar">
    <div class="nav-logo">🏡 LuxeNest</div>
    <div class="nav-links">
        <a href="#">Home</a>
        <a href="#">Listings</a>
        <a href="#">About</a>
        <a href="#">Contact</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ── PAGES ────────────────────────────────────────────────────────────────────
page = st.sidebar.radio("Navigate", ["🏠 Home", "ℹ️ About"], label_visibility="collapsed")

# ════════════════════════════════════════════════════════════════════════════
# HOME PAGE
# ════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":

    # Hero
    st.markdown("""
    <div class="hero">
        <h1>Find Your <span>Dream Home</span></h1>
        <p>Premium properties across Nairobi's most sought-after neighbourhoods.</p>
    </div>
    """, unsafe_allow_html=True)

    # Section title
    st.markdown('<p class="section-title">Featured Listings</p>', unsafe_allow_html=True)
    st.markdown('<p class="section-sub">Handpicked properties just for you</p>', unsafe_allow_html=True)

    # 6 houses — 3 per row
    for row_start in range(0, 6, 3):
        cols = st.columns(3, gap="medium")
        for col, house in zip(cols, houses[row_start:row_start + 3]):
            with col:
                st.markdown(f"""
                <div class="house-card">
                    <img class="house-img" src="{house['img']}" alt="{house['name']}"/>
                    <div class="house-body">
                        <span class="house-badge">{house['badge']}</span>
                        <div class="house-name">{house['name']}</div>
                        <div class="house-location">{house['location']}</div>
                        <div class="house-price">{house['price']}</div>
                        <div class="house-features">
                            <span>🛏 {house['beds']}</span>
                            <span>🚿 {house['baths']}</span>
                            <span>📐 {house['sqft']}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# ABOUT PAGE
# ════════════════════════════════════════════════════════════════════════════
elif page == "ℹ️ About":

    st.markdown("""
    <div class="about-hero">
        <h1>About Bucket list staycation</h1>
        <p>We've been connecting families with exceptional homes across Kenya since 2008.
        Our mission is simple — find you a place where life happens beautifully.</p>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    st.markdown("### Our Numbers")
    s1, s2, s3, s4 = st.columns(4, gap="medium")
    stats = [("1,200+", "Homes Sold"), ("98%", "Client Satisfaction"), ("16+", "Years Experience"), ("50+", "Expert Agents")]
    for col, (num, label) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-number">{num}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Story
    st.markdown("### Our Story")
    st.markdown("""
    Bucket list staycation was founded in Nairobi with a single vision — to make luxury real estate
    accessible, transparent, and personal. Over the years we've grown into one of Kenya's most
    trusted property firms, with a portfolio spanning Karen, Runda, Muthaiga, Westlands, and beyond.

    We believe a home is more than bricks and mortar. It's where milestones are made.
    That's why every client gets a dedicated agent, honest pricing, and zero pressure.
    """)

    st.markdown("<br>", unsafe_allow_html=True)

    # Team
    st.markdown("### Meet the Team")
    t1, t2, t3 = st.columns(3, gap="medium")
    team = [("👩🏾", "Lisa Mugo", "CEO & Founder")]
    for col, (avatar, name, role) in zip([t1, t2, t3], team):
        with col:
            st.markdown(f"""
            <div class="team-card">
                <div class="team-avatar">{avatar}</div>
                <div class="team-name">{name}</div>
                <div class="team-role">{role}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Contact form
    st.markdown("### Get in Touch")
    with st.form("contact_form"):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Your Name")
            email = st.text_input("Email Address")
        with c2:
            phone = st.text_input("Phone Number")
            interest = st.selectbox("I'm interested in", ["Ngong Airbnb", "Nairobi Airbnb", "Renting", ])
        message = st.text_area("Message", placeholder="Tell us what you're looking for...")
        submitted = st.form_submit_button("Send Message")
        if submitted and name:
            st.success(f"Thanks {name}! We'll be in touch within 24 hours. 🏡")

# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    © 2026 <span>Bucket list staycation</span> · Nairobi, Kenya · All rights reserved
</div>
""", unsafe_allow_html=True)