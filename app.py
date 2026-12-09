import math
import re
import time
import requests
import pandas as pd
import geopandas as gpd
import streamlit as st
import folium
from streamlit_folium import st_folium
from urllib.parse import urlencode

# --------------------------------------------------
# GEOQUERY AI — GEOVISION
# Central Berlin | OpenStreetMap | Numbered GIS markers
# --------------------------------------------------

st.set_page_config(
    page_title="GeoQuery AI | GeoVision",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# DESIGN
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: #F3F6F2;
    color: #14263D;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #14263D 0%, #1B344B 100%);
}
[data-testid="stSidebar"] * {
    color: #F3F6F2 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #F3F6F2 !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #263F54 !important;
    border-color: #547084 !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #F3F6F2 !important;
}
[data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"] {
    background-color: #A8D65E !important;
    border-color: #A8D65E !important;
}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stTickBar"] {
    color: #C6D8DC !important;
}
.hero {
    background: linear-gradient(115deg, #14263D, #203E55);
    padding: 30px 34px;
    border-radius: 20px;
    color: white;
    margin-bottom: 24px;
    border: 1px solid #31516A;
}
.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 34px;
    margin: 0;
    color: white;
}
.hero p {
    color: #C6D8DC;
    font-size: 14px;
    margin-top: 8px;
}
.eyebrow {
    color: #A8D65E;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}
.metric-card {
    background: white;
    border: 1px solid #DFE8E2;
    border-radius: 15px;
    padding: 18px;
    min-height: 105px;
    box-shadow: 0 4px 14px rgba(20,38,61,0.04);
}
.metric-label {
    color: #71818A;
    font-size: 12px;
    font-weight: 600;
}
.metric-value {
    color: #14263D;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    margin-top: 8px;
}
.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 21px;
    font-weight: 700;
    color: #14263D;
    margin-top: 22px;
}
.small-note {
    color: #71818A;
    font-size: 12px;
}
.stButton > button {
    background: #0D9290;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 42px;
}
.stButton > button:hover {
    background: #087775;
    color: white;
    border: none;
}
.stDownloadButton > button {
    background: #14263D;
    color: white;
    border-radius: 9px;
}
hr {
    border-color: #DFE8E2;
    margin: 1.4rem 0;
}

/* Refined, consistent Streamlit controls and page spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2.5rem;
    max-width: 1500px;
}
[data-testid="stHeader"] {
    background: rgba(243, 246, 242, 0.88);
}
[data-testid="stSidebar"] {
    border-right: 1px solid #29465B;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
    font-family: 'Space Grotesk', sans-serif;
    letter-spacing: -0.2px;
}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stMultiSelect"] [data-baseweb="select"] {
    border-radius: 11px;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus {
    border-color: #0D9290;
    box-shadow: 0 0 0 1px #0D9290;
}
.stButton > button, .stDownloadButton > button, [data-testid="stLinkButton"] a {
    transition: all 160ms ease-in-out;
    box-shadow: 0 2px 7px rgba(20, 38, 61, 0.10);
}
.stButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stLinkButton"] a:hover {
    transform: translateY(-1px);
    box-shadow: 0 5px 13px rgba(20, 38, 61, 0.15);
}
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DFE8E2;
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 3px 12px rgba(20, 38, 61, 0.04);
}
[data-testid="stDataFrame"] {
    border: 1px solid #DFE8E2;
    border-radius: 12px;
    overflow: hidden;
}
[data-testid="stAlert"] {
    border-radius: 12px;
}
.hero {
    padding: 36px 38px;
    box-shadow: 0 10px 28px rgba(20, 38, 61, 0.10);
}
.hero h1 {
    letter-spacing: -1.2px;
    line-height: 1.12;
}
.hero p {
    max-width: 760px;
    line-height: 1.65;
}
.metric-card {
    transition: transform 160ms ease, box-shadow 160ms ease;
}
.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(20, 38, 61, 0.08);
}
@media (max-width: 768px) {
    .block-container { padding-top: 1rem; }
    .hero { padding: 24px 22px; }
    .hero h1 { font-size: 29px; }
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# STUDY AREA — CENTRAL BERLIN
# --------------------------------------------------

CENTRE_LAT = 52.5163
CENTRE_LON = 13.3777
STUDY_AREA = "Central Berlin"
DATA_COVERAGE_KM = 8

# Category colour and ID prefix are kept consistent on map and table.
CATEGORIES = {
    "Hospitals": {
        "filter": '"amenity"="hospital"',
        "color": "#D9534F",
        "prefix": "H",
    },
    "Pharmacies": {
        "filter": '"amenity"="pharmacy"',
        "color": "#7B61A8",
        "prefix": "PH",
    },
    "Parks": {
        "filter": '"leisure"="park"',
        "color": "#319B68",
        "prefix": "P",
    },
    "Cafes": {
        "filter": '"amenity"="cafe"',
        "color": "#A66A3F",
        "prefix": "C",
    },
    "Schools": {
        "filter": '"amenity"="school"',
        "color": "#D9A52E",
        "prefix": "S",
    },
}

# --------------------------------------------------
# GOOGLE MAPS DIRECTIONS
# --------------------------------------------------

def build_walking_directions_url(destination_lat, destination_lon):
    """Build a Google Maps walking route from Brandenburg Gate to a selected OSM feature."""
    params = {
        "api": "1",
        "origin": f"{CENTRE_LAT:.7f},{CENTRE_LON:.7f}",
        "destination": f"{float(destination_lat):.7f},{float(destination_lon):.7f}",
        "travelmode": "walking",
    }
    return "https://www.google.com/maps/dir/?" + urlencode(params)


# --------------------------------------------------
# DISTANCE AND QUERY INTERPRETATION
# --------------------------------------------------

def calculate_distance(lat1, lon1, lat2, lon2):
    """Return great-circle distance in kilometres."""
    earth_radius_km = 6371.0
    lat1, lon1, lat2, lon2 = map(
        math.radians, [lat1, lon1, lat2, lon2]
    )
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    )
    return earth_radius_km * 2 * math.atan2(
        math.sqrt(a), math.sqrt(1 - a)
    )


def sync_radius_from_query():
    """Update the sidebar radius slider when the user types an explicit km value."""
    current_query = st.session_state.get("home_query", "")
    match = re.search(r"(\d+(?:\.\d+)?)\s*km", current_query.lower())
    if match:
        parsed_radius = float(match.group(1))
        # Keep the slider within its supported 1–8 km range.
        st.session_state.radius_setting = max(1.0, min(parsed_radius, float(DATA_COVERAGE_KM)))


def interpret_query(query, default_radius):
    """Extract a radius and any feature categories explicitly mentioned."""
    query_lower = query.lower()

    radius_match = re.search(r"(\d+(?:\.\d+)?)\s*km", query_lower)
    radius = (
        float(radius_match.group(1))
        if radius_match
        else float(default_radius)
    )
    radius = max(0.1, min(radius, float(DATA_COVERAGE_KM)))

    keywords = {
        "Hospitals": ["hospital", "hospitals", "clinic", "clinics"],
        "Pharmacies": ["pharmacy", "pharmacies", "chemist", "drugstore"],
        "Parks": ["park", "parks", "green space", "green spaces"],
        "Cafes": ["cafe", "cafes", "café", "cafés", "coffee shop", "coffee shops"],
        "Schools": ["school", "schools", "education"],
    }

    requested_categories = []
    for category, terms in keywords.items():
        if any(term in query_lower for term in terms):
            requested_categories.append(category)

    return radius, requested_categories


# --------------------------------------------------
# TRUE GIS BUFFER ANALYSIS
# --------------------------------------------------

def filter_with_gis_buffer(data, radius_km):
    """Create a metric buffer around Brandenburg Gate and keep points inside it.

    Input coordinates are WGS84 (EPSG:4326). The buffer is calculated in
    UTM zone 33N (EPSG:32633), which uses metres and is suitable for Berlin.
    Returns filtered rows and the buffer polygon reprojected to WGS84 for Folium.
    """
    centre_gdf = gpd.GeoDataFrame(
        {"name": ["Brandenburg Gate"]},
        geometry=gpd.points_from_xy([CENTRE_LON], [CENTRE_LAT]),
        crs="EPSG:4326",
    ).to_crs("EPSG:32633")

    centre_point = centre_gdf.geometry.iloc[0]
    buffer_geometry = centre_point.buffer(float(radius_km) * 1000)

    buffer_metric = gpd.GeoDataFrame(
        {"name": [f"{radius_km:g} km search buffer"]},
        geometry=[buffer_geometry],
        crs="EPSG:32633",
    )
    buffer_wgs84 = buffer_metric.to_crs("EPSG:4326")

    if data.empty:
        return data.copy(), buffer_wgs84

    points_wgs84 = gpd.GeoDataFrame(
        data.copy(),
        geometry=gpd.points_from_xy(data["Longitude"], data["Latitude"]),
        crs="EPSG:4326",
    )
    points_metric = points_wgs84.to_crs("EPSG:32633")

    # Calculate projected straight-line distances in metres, then convert to km.
    # Using the same projected CRS as the buffer keeps the GIS analysis consistent.
    projected_distances_km = points_metric.geometry.distance(centre_point) / 1000.0

    # covers() includes points exactly on the buffer boundary.
    inside_buffer = points_metric.geometry.apply(buffer_geometry.covers)
    filtered = data.loc[inside_buffer.to_numpy()].copy()
    filtered["Distance (km)"] = projected_distances_km.loc[inside_buffer].round(2).to_numpy()
    return filtered, buffer_wgs84


# --------------------------------------------------
# OPENSTREETMAP DATA RETRIEVAL
# --------------------------------------------------

@st.cache_data(ttl=1800, show_spinner=False)
def fetch_osm_data():
    """Fetch OSM features within the 8 km data-collection area."""
    query = f"""
    [out:json][timeout:90];
    (
      nwr(around:{DATA_COVERAGE_KM * 1000},{CENTRE_LAT},{CENTRE_LON})["amenity"="hospital"];
      nwr(around:{DATA_COVERAGE_KM * 1000},{CENTRE_LAT},{CENTRE_LON})["amenity"="pharmacy"];
      nwr(around:{DATA_COVERAGE_KM * 1000},{CENTRE_LAT},{CENTRE_LON})["amenity"="school"];
      nwr(around:{DATA_COVERAGE_KM * 1000},{CENTRE_LAT},{CENTRE_LON})["leisure"="park"];
      nwr(around:{DATA_COVERAGE_KM * 1000},{CENTRE_LAT},{CENTRE_LON})["amenity"="cafe"];
    );
    out center tags;
    """

    # Overpass is a shared public service and may occasionally return 502/503/504.
    # Retry briefly, then try another public Overpass instance.
    overpass_endpoints = [
        "https://overpass-api.de/api/interpreter",
        "https://overpass.kumi.systems/api/interpreter",
        "https://overpass.private.coffee/api/interpreter",
    ]
    headers = {"User-Agent": "GeoQueryAI/1.0 educational prototype"}
    payload = None
    last_error = None

    for endpoint in overpass_endpoints:
        for attempt in range(2):
            try:
                response = requests.post(
                    endpoint,
                    data={"data": query},
                    timeout=120,
                    headers=headers,
                )
                response.raise_for_status()
                payload = response.json()
                break
            except requests.exceptions.RequestException as error:
                last_error = error
                # A short pause helps with temporary gateway/rate-limit failures.
                if attempt == 0:
                    time.sleep(2)

        if payload is not None:
            break

    if payload is None:
        raise requests.exceptions.RequestException(
            "All OpenStreetMap Overpass servers are temporarily unavailable. "
            "Please wait a minute and try again. Last error: "
            f"{last_error}"
        )

    records = []
    for element in payload.get("elements", []):
        tags = element.get("tags", {})

        if "lat" in element and "lon" in element:
            lat, lon = element["lat"], element["lon"]
        elif "center" in element:
            lat = element["center"]["lat"]
            lon = element["center"]["lon"]
        else:
            continue

        if tags.get("amenity") == "hospital":
            category = "Hospitals"
        elif tags.get("amenity") == "pharmacy":
            category = "Pharmacies"
        elif tags.get("amenity") == "school":
            category = "Schools"
        elif tags.get("leisure") == "park":
            category = "Parks"
        elif tags.get("amenity") == "cafe":
            category = "Cafes"
        else:
            continue

        distance = calculate_distance(
            CENTRE_LAT, CENTRE_LON, lat, lon
        )
        # OSM features are sometimes mapped without a name. Use a clear,
        # category-specific fallback rather than the vague "Unnamed location".
        singular_feature = {
            "Hospitals": "hospital",
            "Pharmacies": "pharmacy",
            "Parks": "park",
            "Cafes": "cafe",
            "Schools": "school",
        }[category]
        feature_name = (
            tags.get("name")
            or tags.get("brand")
            or tags.get("operator")
            or f"Unnamed {singular_feature} (OpenStreetMap)"
        )

        records.append({
            "Name": feature_name,
            "Category": category,
            "Latitude": lat,
            "Longitude": lon,
            "Distance (km)": round(distance, 2),
        })

    columns = [
        "Name", "Category", "Latitude", "Longitude", "Distance (km)"
    ]
    return pd.DataFrame(records, columns=columns)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"
if "osm_data" not in st.session_state:
    st.session_state.osm_data = None
if "last_query" not in st.session_state:
    st.session_state.last_query = ""
if "last_radius" not in st.session_state:
    st.session_state.last_radius = 2
if "radius_setting" not in st.session_state:
    st.session_state.radius_setting = st.session_state.last_radius
if "last_categories" not in st.session_state:
    st.session_state.last_categories = list(CATEGORIES.keys())
if "load_error" not in st.session_state:
    st.session_state.load_error = ""
# --------------------------------------------------
# SHARED SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.markdown("""
    <div style="padding: 10px 0 22px 0;">
        <div style="font-size: 32px;">🌍</div>
        <div style="font-family:Space Grotesk;font-size:23px;font-weight:700;">
            GeoQuery AI
        </div>
        <div style="font-size:11px;color:#A8D65E;letter-spacing:2px;">
            GEOVISION
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🗺️ Study area")
    st.markdown("""
    <div style="background:#263F54;border:1px solid #547084;border-radius:12px;
                padding:14px;color:#FFFFFF;font-weight:600;">
        📍 Central Berlin, Germany
        <div style="color:#C6D8DC;font-size:12px;margin-top:6px;font-weight:400;">
            Search centre: Brandenburg Gate
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 📍 Search settings")
    radius_setting = st.slider(
        "Search radius (km)",
        min_value=1.0,
        max_value=float(DATA_COVERAGE_KM),
        step=0.5,
        key="radius_setting",
    )
    category_setting = st.multiselect(
        "Select geographic features",
        options=list(CATEGORIES.keys()),
        default=list(CATEGORIES.keys()),
        key="category_setting",
    )
    st.markdown("### ⚙️ Data source")
    st.markdown("OpenStreetMap\n\nOverpass API · cached for 30 minutes.")
    st.caption("Prototype version 1.2")

# --------------------------------------------------
# PAGE 1 — HOME / SEARCH
# --------------------------------------------------

if st.session_state.page == "home":
    st.markdown("""
    <div class="hero">
        <div class="eyebrow">SPATIAL INTELLIGENCE PLATFORM</div>
        <h1>GeoQuery AI</h1>
        <p>Explore places through natural language. Ask geographic questions,
        discover nearby features, and turn your questions into map-based insights.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">💬 What are you looking for?</div>', unsafe_allow_html=True)
    st.caption("Describe the geographic features you want to find in Central Berlin.")

    query = st.text_input(
        "Your geographic question",
        value=st.session_state.last_query,
        placeholder="e.g. Find pharmacies and cafes within 3 km",
        key="home_query",
        on_change=sync_radius_from_query,
        label_visibility="collapsed",
    )
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    search_col, hint_col = st.columns([1, 2])
    with search_col:
        search_button = st.button(
            "🔎  Search locations",
            type="primary",
            use_container_width=True,
            on_click=sync_radius_from_query,
        )
    with hint_col:
        st.caption("Try: ‘Find hospitals within 5 km’ or ‘Show parks and cafes’.")

    st.markdown("""
    <div style="background:#FFFFFF;border:1px solid #DFE8E2;border-radius:16px;
                padding:22px;margin-top:26px;">
      <div style="font-family:Space Grotesk;font-size:18px;font-weight:700;color:#14263D;">
        Your geographic workspace
      </div>
      <p style="color:#71818A;margin-bottom:12px;">
        GeoQuery AI interprets your request, retrieves matching OpenStreetMap features,
        calculates their distance from Brandenburg Gate, and displays the results on an interactive map.
      </p>
      <div style="display:flex;flex-wrap:wrap;gap:8px;">
        <span style="background:#EAF3EF;padding:7px 11px;border-radius:20px;color:#315B50;font-size:12px;">Natural-language search</span>
        <span style="background:#EAF3EF;padding:7px 11px;border-radius:20px;color:#315B50;font-size:12px;">Interactive map</span>
        <span style="background:#EAF3EF;padding:7px 11px;border-radius:20px;color:#315B50;font-size:12px;">Distance analysis</span>
        <span style="background:#EAF3EF;padding:7px 11px;border-radius:20px;color:#315B50;font-size:12px;">Downloadable results</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.load_error:
        st.error(st.session_state.load_error)

    if search_button:
        if not query.strip():
            st.warning("Please enter a geographic question first.")
        elif not category_setting:
            st.warning("Please select at least one feature category in Search settings.")
        else:
            st.session_state.last_query = query.strip()
            interpreted_radius, _ = interpret_query(query, radius_setting)
            st.session_state.last_radius = interpreted_radius
            st.session_state.last_categories = list(category_setting)
            st.session_state.load_error = ""
            try:
                with st.spinner("Retrieving geographic data from OpenStreetMap..."):
                    st.session_state.osm_data = fetch_osm_data()
                st.session_state.page = "results"
                st.rerun()
            except requests.exceptions.Timeout:
                st.session_state.load_error = "The OpenStreetMap server took too long to respond. Please try again."
                st.rerun()
            except requests.exceptions.RequestException as error:
                st.session_state.load_error = f"Could not retrieve geographic data: {error}"
                st.rerun()
            except Exception as error:
                st.session_state.load_error = f"An unexpected error occurred: {error}"
                st.rerun()

# --------------------------------------------------
# PAGE 2 — SPATIAL RESULTS
# --------------------------------------------------

else:
    top_left, top_right = st.columns([3, 1])
    with top_left:
        st.markdown("""
        <div class="hero">
            <div class="eyebrow">GEOVISION · ANALYSIS WORKSPACE</div>
            <h1>Spatial search results</h1>
            <p>Your matching locations, mapped and organised in one place.</p>
        </div>
        """, unsafe_allow_html=True)
    with top_right:
        st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
        if st.button("← Back to search", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()

    if st.session_state.osm_data is None:
        st.warning("There are no search results yet. Return to the home page and run a search.")
        if st.button("Go to search"):
            st.session_state.page = "home"
            st.rerun()
    else:
        data = st.session_state.osm_data.copy()
        effective_radius, query_categories = interpret_query(
            st.session_state.last_query,
            st.session_state.last_radius,
        )
        enabled_categories = st.session_state.last_categories
        selected_categories = (
            [category for category in query_categories if category in enabled_categories]
            if query_categories else enabled_categories
        )

        if not selected_categories:
            st.warning("The category mentioned in your query is not enabled in Search settings. Go back and enable it.")
            st.stop()

        category_matches = data[
            data["Category"].isin(selected_categories)
        ].copy()
        results, buffer_wgs84 = filter_with_gis_buffer(
            category_matches, effective_radius
        )
        results = results.sort_values(
            ["Distance (km)", "Category", "Name"]
        ).reset_index(drop=True)

        results["Marker ID"] = ""
        for category in selected_categories:
            mask = results["Category"] == category
            prefix = CATEGORIES[category]["prefix"]
            results.loc[mask, "Marker ID"] = [
                f"{prefix}{number}" for number in range(1, int(mask.sum()) + 1)
            ]

        st.markdown(f"**Your search:** {st.session_state.last_query}")
        st.caption(f"Study area: {STUDY_AREA}, Germany  ·  GIS buffer: {effective_radius:g} km  ·  Spatial filter: GeoPandas + Shapely  ·  Data source: OpenStreetMap")

        st.markdown('<div class="section-title">📊 Spatial overview</div>', unsafe_allow_html=True)
        metric_categories = list(selected_categories)
        metric_columns = st.columns(1 + len(metric_categories))
        with metric_columns[0]:
            st.markdown(f"<div class='metric-card'><div class='metric-label'>TOTAL RESULTS</div><div class='metric-value'>{len(results)}</div></div>", unsafe_allow_html=True)
        for index, category in enumerate(metric_categories):
            count = int((results["Category"] == category).sum())
            color = CATEGORIES[category]["color"]
            with metric_columns[index + 1]:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>{category.upper()}</div><div class='metric-value' style='color:{color};'>{count}</div></div>", unsafe_allow_html=True)

        from html import escape

        # --------------------------------------------------
        # NEAREST FACILITY ANALYSIS
        # Distances are measured from the selected study centre.
        # --------------------------------------------------
        st.markdown('<div class="section-title">📍 Nearest facility analysis</div>', unsafe_allow_html=True)
        nearest_category_options = ["All selected categories"] + selected_categories
        nearest_category = st.selectbox(
            "Find the nearest facility in:",
            options=nearest_category_options,
            key="nearest_category_filter",
        )
        if nearest_category == "All selected categories":
            nearest_candidates = results
        else:
            nearest_candidates = results[results["Category"] == nearest_category]

        nearest_facility = None
        if nearest_candidates.empty:
            st.info("No facilities in this category were found inside the current GIS buffer.")
        else:
            nearest_facility = nearest_candidates.sort_values(
                ["Distance (km)", "Name"]
            ).iloc[0]
            nearest_col, distance_col, category_col = st.columns([2, 1, 1])
            with nearest_col:
                nearest_name_html = escape(str(nearest_facility["Name"]))
                st.markdown(
                    f"<div class='metric-card'><div class='metric-label'>NEAREST FACILITY FROM BRANDENBURG GATE</div>"
                    f"<div class='metric-value' style='font-size:21px;'>{nearest_name_html}</div>"
                    f"<div class='small-note'>{escape(str(nearest_facility['Marker ID']))} · "
                    f"{escape(str(nearest_facility['Category']))}</div></div>",
                    unsafe_allow_html=True,
                )
            with distance_col:
                st.metric("Straight-line distance", f"{nearest_facility['Distance (km)']:.2f} km")
            with category_col:
                st.metric("Search radius", f"{effective_radius:g} km")
            nearest_directions_url = build_walking_directions_url(
                nearest_facility["Latitude"], nearest_facility["Longitude"]
            )
            st.link_button("🧭 Directions to nearest facility", nearest_directions_url)
            st.caption(
                "Nearest is determined by the smallest straight-line distance from Brandenburg Gate "
                "among facilities inside the current GIS buffer. Walking routes may be longer."
            )

        st.markdown('<div class="section-title">🌐 Interactive geographic map</div>', unsafe_allow_html=True)
        st.caption("Select a marker to view its name and distance. Closely spaced locations are grouped into clusters; zoom in to separate them.")

        map_object = folium.Map(
            location=[CENTRE_LAT, CENTRE_LON], zoom_start=13,
            tiles="OpenStreetMap", control_scale=True,
        )
        folium.Marker(
            location=[CENTRE_LAT, CENTRE_LON],
            tooltip="Search centre: Brandenburg Gate",
            popup="Brandenburg Gate — Central Berlin",
            icon=folium.Icon(color="blue", icon="star"),
        ).add_to(map_object)
        # Display the same projected GIS buffer used for spatial filtering.
        folium.GeoJson(
            data=buffer_wgs84.__geo_interface__,
            name="GIS buffer boundary",
            style_function=lambda feature: {
                "color": "#0D9290",
                "weight": 3,
                "fillColor": "#0D9290",
                "fillOpacity": 0.08,
            },
            tooltip=f"{effective_radius:g} km GIS buffer",
        ).add_to(map_object)

        from folium.plugins import MarkerCluster
        marker_cluster = MarkerCluster(name="Search results", show=True).add_to(map_object)
        for _, row in results.iterrows():
            category = row["Category"]
            color = CATEGORIES[category]["color"]
            marker_id = row["Marker ID"]
            safe_name = escape(str(row["Name"]))
            popup_html = (
                f"<div style='font-family:Arial;min-width:170px;'>"
                f"<b style='color:{color};'>{marker_id} — {safe_name}</b><br>"
                f"Category: {escape(category)}<br>Distance: {row['Distance (km)']} km</div>"
            )
            folium.Marker(
                location=[row["Latitude"], row["Longitude"]],
                tooltip=f"{marker_id} — {row['Name']}",
                popup=folium.Popup(popup_html, max_width=280),
                icon=folium.DivIcon(
                    html=f"<div style='background:{color};color:#fff;width:38px;height:38px;"
                         f"border-radius:50%;border:2px solid #fff;display:flex;align-items:center;"
                         f"justify-content:center;font-family:Arial;font-size:11px;font-weight:700;"
                         f"box-shadow:0 2px 6px rgba(0,0,0,.35);white-space:nowrap;'>{marker_id}</div>",
                    icon_size=(38, 38), icon_anchor=(19, 19),
                ),
            ).add_to(marker_cluster)

        # Highlight the nearest facility with a separate gold marker.
        if nearest_facility is not None:
            folium.Marker(
                location=[nearest_facility["Latitude"], nearest_facility["Longitude"]],
                tooltip=f"Nearest: {nearest_facility['Name']}",
                popup=(
                    f"Nearest facility: {escape(str(nearest_facility['Name']))}<br>"
                    f"Category: {escape(str(nearest_facility['Category']))}<br>"
                    f"Straight-line distance: {nearest_facility['Distance (km)']} km"
                ),
                icon=folium.Icon(color="orange", icon="star"),
            ).add_to(map_object)

        folium.LayerControl(collapsed=True).add_to(map_object)
        st_folium(map_object, use_container_width=True, height=590, returned_objects=[])

        st.markdown('<div class="section-title">📋 Detailed geographic results</div>', unsafe_allow_html=True)
        if results.empty:
            st.info("No matching locations were found within this search radius. Try a larger radius or different categories.")
        else:
            display_results = results[["Marker ID", "Name", "Category", "Distance (km)"]].copy()
            st.dataframe(display_results, use_container_width=True, hide_index=True)
            csv_data = display_results.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Download results as CSV", data=csv_data,
                file_name="geoquery_central_berlin_results.csv", mime="text/csv",
            )

            st.markdown("#### 🧭 Get directions to a location")
            chosen_id = st.selectbox(
                "Choose a facility from the results table",
                options=results["Marker ID"].tolist(),
                format_func=lambda marker_id: (
                    f"{marker_id} — "
                    f"{results.loc[results['Marker ID'] == marker_id, 'Name'].iloc[0]}"
                ),
            )
            chosen = results.loc[results["Marker ID"] == chosen_id].iloc[0]
            directions_url = build_walking_directions_url(
                chosen["Latitude"], chosen["Longitude"]
            )
            st.link_button("Open walking directions in Google Maps", directions_url)
            st.caption(
                f"Selected destination: {chosen['Name']} "
                f"({float(chosen['Latitude']):.6f}, {float(chosen['Longitude']):.6f}). "
                "The route starts at Brandenburg Gate. Google Maps calculates the walking route."
            )

        st.markdown("---")
        st.markdown(
            '<div class="small-note">Data source: © OpenStreetMap contributors. '
            'Retrieved through the Overpass API. Results depend on OpenStreetMap coverage and accuracy.</div>',
            unsafe_allow_html=True,
        )

st.markdown("""
<div style="text-align:center;padding:25px 0 10px 0;color:#82918D;font-size:11px;">
    GEOVISION · GEOQUERY AI · SPATIAL INTELLIGENCE PROTOTYPE
</div>
""", unsafe_allow_html=True)
