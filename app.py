import streamlit as st
import asyncio
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import textwrap
import asyncio
import json
import re
import urllib.parse
import urllib.request
import urllib.error
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor

# -------------------------------
# SmartProperty AI - Advanced Demo
# -------------------------------
st.set_page_config(
    page_title="SmartProperty AI",
    page_icon="🏡",
    layout="wide"
)

st.markdown("""
<style>

/* =========================================
   SMARTPROPERTY AI — IPHONE LIQUID GLASS
========================================= */

:root {
    --glass-white: rgba(255, 255, 255, 0.20);
    --glass-border: rgba(255, 255, 255, 0.62);
    --glass-shadow: 0 12px 40px rgba(40, 70, 120, 0.10);
    --text-main: #17243a;
    --text-muted: #687991;
    --blue-glow: rgba(105, 180, 255, 0.28);
}

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(
            circle at 12% 12%,
            rgba(105, 190, 255, 0.30),
            transparent 34%
        ),
        radial-gradient(
            circle at 88% 18%,
            rgba(174, 150, 255, 0.24),
            transparent 36%
        ),
        radial-gradient(
            circle at 50% 90%,
            rgba(130, 220, 255, 0.22),
            transparent 40%
        ),
        linear-gradient(
            135deg,
            #eaf4ff,
            #f5f7ff 48%,
            #e9f1ff
        ) !important;

    color: var(--text-main);
    font-family: "Inter", -apple-system, BlinkMacSystemFont,
                 "Segoe UI", sans-serif;
}

/* MAIN CONTENT WIDTH */

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: var(--text-main) !important;
    font-weight: 750 !important;
    letter-spacing: -0.7px;
}

/* =========================================
   TRANSPARENT GLASS SIDEBAR
========================================= */

section[data-testid="stSidebar"] {
    background: rgba(255, 255, 255, 0.22) !important;
    border-right: 1px solid rgba(255,255,255,0.65);
    backdrop-filter: blur(35px) saturate(180%);
    -webkit-backdrop-filter: blur(35px) saturate(180%);
    box-shadow: 8px 0 35px rgba(60, 100, 160, 0.08);
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
    padding: 2rem 1.2rem;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stCaption {
    color: #263b58 !important;
}

/* SIDEBAR SELECT BOXES */

section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: rgba(255,255,255,0.38) !important;
    border: 1px solid rgba(255,255,255,0.85) !important;
    border-radius: 15px !important;
    backdrop-filter: blur(20px);
    box-shadow: inset 0 1px 2px rgba(255,255,255,0.9);
}

/* SIDEBAR INPUTS */

section[data-testid="stSidebar"] input {
    background: rgba(255,255,255,0.38) !important;
    color: #17243a !important;
    border: 1px solid rgba(255,255,255,0.85) !important;
    border-radius: 15px !important;
}

/* SIDEBAR SPACING */

section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.9rem;
}

/* =========================================
   GLASS METRIC CARDS
========================================= */

[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;

    background: rgba(255,255,255,0.30) !important;
    border: 1px solid rgba(255,255,255,0.82) !important;
    border-radius: 23px !important;

    padding: 20px 17px !important;

    backdrop-filter: blur(28px) saturate(180%);
    -webkit-backdrop-filter: blur(28px) saturate(180%);

    box-shadow:
        0 12px 35px rgba(50,80,130,0.09),
        inset 0 1px 2px rgba(255,255,255,0.95);

    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    box-shadow:
        0 18px 42px rgba(60,110,180,0.15),
        0 0 22px rgba(255,255,255,0.8),
        inset 0 1px 2px white;
}

[data-testid="stMetricLabel"] {
    color: var(--text-muted) !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"] {
    color: #172b49 !important;
    font-weight: 780 !important;
    overflow-wrap: anywhere !important;
}

/* =========================================
   GLASS PROPERTY CARDS
========================================= */

div[data-testid="stVerticalBlockBorderWrapper"]:has(
    [class*="st-key-property-card-"]
) {
    position: relative;
    overflow: hidden;

    background: rgba(255,255,255,0.25) !important;
    border: 1px solid rgba(255,255,255,0.82) !important;
    border-radius: 26px !important;

    backdrop-filter: blur(32px) saturate(190%);
    -webkit-backdrop-filter: blur(32px) saturate(190%);

    box-shadow:
        0 15px 45px rgba(45,75,125,0.10),
        inset 0 1px 2px rgba(255,255,255,0.95);

    transition: all 0.35s ease;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(
    [class*="st-key-property-card-"]
):hover {
    transform: translateY(-7px);
    background: rgba(255,255,255,0.42) !important;
    box-shadow:
        0 22px 55px rgba(45,90,155,0.16),
        0 0 25px rgba(255,255,255,0.8);
}

/* PROPERTY CARD CONTENT */

div[data-testid="stVerticalBlockBorderWrapper"]:has(
    [class*="st-key-property-card-"]
) > div {
    background: transparent !important;
}

/* PROPERTY IMAGES */

div[data-testid="stVerticalBlockBorderWrapper"]:has(
    [class*="st-key-property-card-"]
) [data-testid="stImage"] img {
    border-radius: 19px !important;
    object-fit: cover;
}

/* PROPERTY PRICE */

.property-price {
    color: #347fc7 !important;
    font-size: 25px;
    font-weight: 800;
}

/* =========================================
   GLASS INPUTS
========================================= */

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: rgba(255,255,255,0.40) !important;
    border: 1px solid rgba(255,255,255,0.90) !important;
    border-radius: 14px !important;
    color: #17243a !important;
    backdrop-filter: blur(18px);
}

/* =========================================
   GLASS BUTTONS
========================================= */

.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    background: rgba(255,255,255,0.38) !important;
    color: #1b4775 !important;

    border: 1px solid rgba(255,255,255,0.90) !important;
    border-radius: 16px !important;

    backdrop-filter: blur(22px);
    -webkit-backdrop-filter: blur(22px);

    box-shadow:
        0 7px 22px rgba(50,90,150,0.09),
        inset 0 1px 2px white;

    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stLinkButton > a:hover {
    background: rgba(255,255,255,0.72) !important;
    border-color: white !important;
    transform: translateY(-3px);
    box-shadow: 0 12px 28px rgba(65,130,200,0.16);
}

/* =========================================
   GLASS TABLES AND EXPANDERS
========================================= */

[data-testid="stDataFrame"],
[data-testid="stExpander"],
[data-testid="stAlert"] {
    border: 1px solid rgba(255,255,255,0.75);
    border-radius: 19px !important;
    overflow: hidden;
}

/* GENERAL DIVIDERS */

hr {
    border-color: rgba(255,255,255,0.75) !important;
}

/* RESPONSIVE MOBILE DESIGN */

@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    h1 {
        font-size: 28px !important;
    }

    [data-testid="stMetric"] {
        border-radius: 18px !important;
        padding: 14px !important;
    }
}


/* LIQUID GLASS OVERRIDES — remove dark/black widget surfaces */
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stHorizontalBlock"],
[data-testid="stExpander"],
[data-testid="stPopover"],
[data-testid="stDataFrame"],
[data-testid="stTable"],
[data-testid="stAlert"] {
    background: rgba(255,255,255,0.22) !important;
    border: 1px solid rgba(255,255,255,0.72) !important;
    border-radius: 22px !important;
    backdrop-filter: blur(28px) saturate(175%) !important;
    -webkit-backdrop-filter: blur(28px) saturate(175%) !important;
    box-shadow: 0 12px 38px rgba(48,82,130,0.08), inset 0 1px 2px rgba(255,255,255,0.8) !important;
}

/* All select/radio/slider surfaces use translucent glass, not Streamlit dark defaults. */
[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-testid="stNumberInput"] [data-baseweb="input"] > div,
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
    background: rgba(255,255,255,0.40) !important;
    color: #172b49 !important;
    border: 1px solid rgba(255,255,255,0.88) !important;
    border-radius: 15px !important;
    box-shadow: inset 0 1px 2px rgba(255,255,255,0.85) !important;
    backdrop-filter: blur(22px) saturate(170%) !important;
}

[data-baseweb="select"] *,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea { color: #172b49 !important; }

[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    background: rgba(255,255,255,0.16) !important;
    border: 1px solid rgba(255,255,255,0.62) !important;
    border-radius: 22px !important;
    overflow: hidden !important;
    backdrop-filter: blur(22px) saturate(170%) !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="input"] > div {
    background: rgba(255,255,255,0.42) !important;
    color: #172b49 !important;
}


/* =========================================
   SMARTPROPERTY AI — REFINED APPLE LIQUID GLASS
   Exhibition-safe visual layer: CSS only
========================================= */

:root {
    --lg-ink: #172235;
    --lg-muted: #637187;
    --lg-edge: rgba(255,255,255,.78);
    --lg-surface: rgba(255,255,255,.24);
    --lg-surface-strong: rgba(255,255,255,.42);
    --lg-shadow: 0 18px 48px rgba(34, 52, 78, .11);
}

/* Calm ambient canvas: neutral, premium, no neon gradients */
.stApp {
    background:
      radial-gradient(ellipse at 14% 8%, rgba(255,255,255,.92), transparent 34%),
      radial-gradient(ellipse at 88% 16%, rgba(211,226,241,.62), transparent 38%),
      radial-gradient(ellipse at 52% 100%, rgba(224,232,240,.72), transparent 44%),
      linear-gradient(145deg, #edf1f5 0%, #e7edf3 48%, #f4f6f8 100%) !important;
    color: var(--lg-ink);
}

/* Main content gets a little more breathing room */
.block-container {
    max-width: 1480px;
    padding-top: 2.1rem;
    padding-bottom: 4.5rem;
}

/* Apple-like typography */
h1, h2, h3, h4 {
    letter-spacing: -.045em !important;
    color: #172235 !important;
}
p, label, .stCaption, [data-testid="stMarkdownContainer"] {
    text-rendering: optimizeLegibility;
}

/* Deep, translucent sidebar */
section[data-testid="stSidebar"] {
    background: rgba(247,250,253,.30) !important;
    border-right: 1px solid rgba(255,255,255,.82) !important;
    box-shadow: 12px 0 42px rgba(40,55,75,.07) !important;
    backdrop-filter: blur(38px) saturate(185%) !important;
    -webkit-backdrop-filter: blur(38px) saturate(185%) !important;
}
section[data-testid="stSidebar"] > div {
    background: transparent !important;
}

/* Shared liquid-glass surface treatment */
[data-testid="stMetric"],
[data-testid="stExpander"],
[data-testid="stAlert"],
[data-testid="stDataFrame"],
[data-testid="stTable"],
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"],
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg,
        rgba(255,255,255,.43) 0%,
        rgba(255,255,255,.19) 48%,
        rgba(235,242,249,.27) 100%) !important;
    border: 1px solid rgba(255,255,255,.82) !important;
    border-top-color: rgba(255,255,255,.98) !important;
    border-radius: 24px !important;
    backdrop-filter: blur(34px) saturate(185%) !important;
    -webkit-backdrop-filter: blur(34px) saturate(185%) !important;
    box-shadow:
        0 16px 42px rgba(39,57,82,.085),
        inset 0 1px 1px rgba(255,255,255,.96),
        inset 0 -1px 0 rgba(255,255,255,.22) !important;
}

/* Gentle specular highlight on bordered content surfaces */
div[data-testid="stVerticalBlockBorderWrapper"] {
    position: relative;
    overflow: hidden;
}
div[data-testid="stVerticalBlockBorderWrapper"]::before {
    content: "";
    position: absolute;
    inset: 0 0 auto 0;
    height: 1px;
    background: linear-gradient(90deg,
        transparent, rgba(255,255,255,.98), transparent);
    pointer-events: none;
    z-index: 1;
}
div[data-testid="stVerticalBlockBorderWrapper"] > div {
    background: transparent !important;
}

/* Metric cards: clearer hierarchy and subtle lift */
[data-testid="stMetric"] {
    padding: 19px 20px !important;
    transition: transform .28s ease, box-shadow .28s ease,
                background .28s ease !important;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow:
      0 22px 50px rgba(39,57,82,.13),
      inset 0 1px 1px rgba(255,255,255,.98) !important;
}
[data-testid="stMetricLabel"] {
    color: #64748b !important;
    font-weight: 650 !important;
}
[data-testid="stMetricValue"] {
    color: #172235 !important;
    font-weight: 760 !important;
}

/* Form controls: translucent, softly inset */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div {
    background: rgba(255,255,255,.43) !important;
    color: #172235 !important;
    border: 1px solid rgba(255,255,255,.90) !important;
    border-radius: 16px !important;
    box-shadow:
      inset 0 1px 2px rgba(255,255,255,.95),
      0 4px 14px rgba(40,55,75,.035) !important;
    backdrop-filter: blur(24px) saturate(175%) !important;
    -webkit-backdrop-filter: blur(24px) saturate(175%) !important;
}
[data-baseweb="select"] *,
.stTextInput input::placeholder,
.stNumberInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #66758a !important;
}

/* Buttons: floating glass pills */
.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    background: linear-gradient(145deg,
      rgba(255,255,255,.72), rgba(238,244,250,.34)) !important;
    color: #203c5d !important;
    border: 1px solid rgba(255,255,255,.96) !important;
    border-radius: 999px !important;
    padding: .48rem 1.05rem !important;
    box-shadow:
      0 8px 22px rgba(37,57,82,.085),
      inset 0 1px 1px rgba(255,255,255,1) !important;
    backdrop-filter: blur(24px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(24px) saturate(180%) !important;
    font-weight: 650 !important;
    transition: transform .22s ease, box-shadow .22s ease,
                background .22s ease !important;
}
.stButton > button:hover,
.stDownloadButton > button:hover,
.stLinkButton > a:hover {
    transform: translateY(-2px);
    background: rgba(255,255,255,.82) !important;
    box-shadow:
      0 13px 28px rgba(37,57,82,.13),
      inset 0 1px 1px #fff !important;
}

/* Tabs become a clean floating segmented control */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: rgba(255,255,255,.27) !important;
    border: 1px solid rgba(255,255,255,.78) !important;
    border-radius: 999px !important;
    padding: 5px !important;
    backdrop-filter: blur(26px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(26px) saturate(180%) !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 999px !important;
    color: #596a80 !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(255,255,255,.78) !important;
    box-shadow: 0 4px 14px rgba(40,55,75,.08),
                inset 0 1px 1px #fff !important;
    color: #172235 !important;
}

/* Expanders and data views */
[data-testid="stExpander"] summary {
    color: #26364b !important;
    font-weight: 650 !important;
}
[data-testid="stDataFrame"] {
    overflow: hidden;
}
hr {
    border-color: rgba(255,255,255,.82) !important;
}

/* Keep embedded maps, media and images crisp inside glass layouts */
[data-testid="stImage"] img,
iframe {
    border-radius: 18px;
}

/* Respect reduced-motion preferences */
@media (prefers-reduced-motion: reduce) {
    /* Keep the requested ambient visuals alive, but slow and soften them. */
    .stApp:before { animation-duration: 64s !important; opacity: .20 !important; }
    .stApp:after  { animation-duration: 82s !important; opacity: .16 !important; }
    .stApp hr { animation-duration: 28s !important; }
    .stApp button, .stApp a, .stApp input, .stApp textarea {
        transition-duration: .18s !important;
    }
}
@media (max-width: 768px) {
    .block-container {
        padding: 1rem .8rem 3rem;
    }
    [data-testid="stMetric"],
    [data-testid="stExpander"],
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 19px !important;
    }
}



/* =========================================================
   EXHIBITION POLISH — 3D LIQUID GLASS + SOFT PAGE ENTRANCE
   CSS-only: keeps Streamlit widgets and app logic unchanged
========================================================= */

/* Gentle page entrance when the app loads */
@keyframes sp-page-arrive {
    0%   { opacity: 0; transform: translateY(13px) scale(.995); filter: blur(5px); }
    65%  { opacity: 1; filter: blur(0); }
    100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
}
@keyframes sp-soft-glow {
    0%, 100% { box-shadow: 0 10px 24px rgba(38,76,125,.10), inset 0 1px 1px rgba(255,255,255,.98), inset 0 -3px 0 rgba(85,120,165,.08); }
    50%      { box-shadow: 0 14px 32px rgba(38,76,125,.16), 0 0 20px rgba(255,255,255,.55), inset 0 1px 1px #fff, inset 0 -3px 0 rgba(85,120,165,.08); }
}
@keyframes sp-shine-pass {
    0%   { transform: translateX(-160%) skewX(-18deg); opacity: 0; }
    18%  { opacity: .72; }
    55%, 100% { transform: translateX(260%) skewX(-18deg); opacity: 0; }
}
.block-container {
    animation: sp-page-arrive .85s cubic-bezier(.2,.75,.25,1) both;
}

/* A little depth on every regular action button */
.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    position: relative !important;
    overflow: hidden !important;
    isolation: isolate;
    transform: translateY(0) perspective(700px) rotateX(0deg) !important;
    box-shadow:
        0 7px 0 rgba(92,119,153,.13),
        0 11px 23px rgba(34,62,98,.12),
        inset 0 1.5px 1px rgba(255,255,255,1),
        inset 0 -1px 0 rgba(105,135,170,.12) !important;
    transition:
        transform .22s cubic-bezier(.2,.8,.2,1),
        box-shadow .22s ease,
        filter .22s ease,
        background .22s ease !important;
}
.stButton > button::before,
.stDownloadButton > button::before,
.stLinkButton > a::before {
    content: "";
    position: absolute;
    z-index: -1;
    top: 0;
    bottom: 0;
    left: 0;
    width: 42%;
    pointer-events: none;
    background: linear-gradient(100deg, transparent, rgba(255,255,255,.68), transparent);
    transform: translateX(-160%) skewX(-18deg);
}
.stButton > button:hover,
.stDownloadButton > button:hover,
.stLinkButton > a:hover {
    transform: translateY(-3px) perspective(700px) rotateX(2deg) !important;
    filter: saturate(1.06);
    box-shadow:
        0 9px 0 rgba(92,119,153,.10),
        0 17px 30px rgba(34,62,98,.17),
        0 0 18px rgba(255,255,255,.65),
        inset 0 1.5px 1px #fff,
        inset 0 -1px 0 rgba(105,135,170,.10) !important;
}
.stButton > button:hover::before,
.stDownloadButton > button:hover::before,
.stLinkButton > a:hover::before {
    animation: sp-shine-pass .85s ease-out;
}
.stButton > button:active,
.stDownloadButton > button:active,
.stLinkButton > a:active {
    transform: translateY(3px) scale(.992) !important;
    box-shadow:
        0 2px 0 rgba(92,119,153,.12),
        0 4px 10px rgba(34,62,98,.10),
        inset 0 2px 5px rgba(67,91,122,.12),
        inset 0 1px 1px rgba(255,255,255,.85) !important;
}

/* Main Search Properties CTA — raised, sculpted glass button */
.st-key-run_unified_property_search button {
    min-height: 54px !important;
    padding: .78rem 1.5rem !important;
    border: 1px solid rgba(255,255,255,.98) !important;
    border-radius: 19px !important;
    color: #173b65 !important;
    font-size: 1.02rem !important;
    font-weight: 780 !important;
    letter-spacing: -.015em !important;
    background:
        linear-gradient(155deg, rgba(255,255,255,.96) 0%, rgba(239,247,255,.82) 42%, rgba(208,226,246,.70) 100%) !important;
    box-shadow:
        0 5px 0 rgba(116,145,180,.24),
        0 12px 26px rgba(47,88,140,.17),
        0 0 0 1px rgba(255,255,255,.48),
        inset 0 2px 2px rgba(255,255,255,1),
        inset 0 -3px 5px rgba(91,132,181,.12) !important;
    animation: sp-soft-glow 5s ease-in-out 1.1s infinite;
}
.st-key-run_unified_property_search button:hover {
    transform: translateY(-4px) perspective(800px) rotateX(2deg) !important;
    background:
        linear-gradient(155deg, rgba(255,255,255,1) 0%, rgba(232,244,255,.94) 48%, rgba(197,220,247,.84) 100%) !important;
    box-shadow:
        0 8px 0 rgba(116,145,180,.20),
        0 19px 36px rgba(47,88,140,.22),
        0 0 25px rgba(255,255,255,.82),
        inset 0 2px 2px #fff,
        inset 0 -3px 5px rgba(91,132,181,.10) !important;
}
.st-key-run_unified_property_search button:active {
    transform: translateY(3px) scale(.99) !important;
    animation: none !important;
    box-shadow:
        0 2px 0 rgba(116,145,180,.20),
        0 4px 10px rgba(47,88,140,.12),
        inset 0 3px 7px rgba(91,132,181,.18) !important;
}

/* Gentle staggered arrival for the first-level dashboard sections */
.block-container > div {
    animation: sp-page-arrive .72s cubic-bezier(.2,.75,.25,1) both;
}
.block-container > div:nth-child(2) { animation-delay: .07s; }
.block-container > div:nth-child(3) { animation-delay: .13s; }
.block-container > div:nth-child(4) { animation-delay: .19s; }

/* =========================================================
   GLOBAL APP-WIDE BUTTON SYSTEM — ALL BUTTONS A TO Z
   Applies the same sculpted 3D liquid-glass interaction to
   Streamlit buttons, form submits, download/link buttons,
   and embedded app buttons without changing Python logic.
========================================================= */
.stApp button:not(:disabled),
.stApp [role="button"],
.stApp [data-testid="stLinkButton"] a,
.stApp a[data-testid="stPageLink"] {
    position: relative !important;
    overflow: hidden !important;
    isolation: isolate;
    border: 1px solid rgba(255,255,255,.94) !important;
    border-radius: 16px !important;
    background: linear-gradient(150deg,
        rgba(255,255,255,.88) 0%,
        rgba(242,248,255,.68) 52%,
        rgba(218,233,250,.56) 100%) !important;
    color: #1d426b !important;
    box-shadow:
        0 5px 0 rgba(100,128,163,.15),
        0 10px 22px rgba(36,65,103,.11),
        inset 0 1.5px 1px rgba(255,255,255,1),
        inset 0 -2px 3px rgba(91,125,166,.09) !important;
    backdrop-filter: blur(22px) saturate(175%) !important;
    -webkit-backdrop-filter: blur(22px) saturate(175%) !important;
    transition:
        transform .22s cubic-bezier(.2,.8,.2,1),
        box-shadow .22s ease,
        filter .22s ease,
        background .22s ease !important;
}

/* Shine layer shared by every button */
.stApp button:not(:disabled)::after,
.stApp [role="button"]::after,
.stApp [data-testid="stLinkButton"] a::after,
.stApp a[data-testid="stPageLink"]::after {
    content: "";
    position: absolute;
    z-index: 2;
    top: -15%;
    bottom: -15%;
    left: -55%;
    width: 38%;
    pointer-events: none;
    background: linear-gradient(100deg,
        transparent 0%, rgba(255,255,255,.12) 25%,
        rgba(255,255,255,.78) 50%, rgba(255,255,255,.12) 75%, transparent 100%);
    transform: translateX(-160%) skewX(-18deg);
    opacity: 0;
}

.stApp button:not(:disabled):hover,
.stApp [role="button"]:hover,
.stApp [data-testid="stLinkButton"] a:hover,
.stApp a[data-testid="stPageLink"]:hover {
    transform: translateY(-3px) perspective(750px) rotateX(2deg) !important;
    filter: saturate(1.08) brightness(1.015);
    background: linear-gradient(150deg,
        rgba(255,255,255,.98), rgba(239,247,255,.84) 55%, rgba(211,230,250,.72)) !important;
    box-shadow:
        0 8px 0 rgba(100,128,163,.11),
        0 17px 30px rgba(36,65,103,.17),
        0 0 18px rgba(255,255,255,.62),
        inset 0 1.5px 1px #fff,
        inset 0 -2px 3px rgba(91,125,166,.08) !important;
}

.stApp button:not(:disabled):hover::after,
.stApp [role="button"]:hover::after,
.stApp [data-testid="stLinkButton"] a:hover::after,
.stApp a[data-testid="stPageLink"]:hover::after {
    animation: sp-shine-pass .85s ease-out;
}

.stApp button:not(:disabled):active,
.stApp [role="button"]:active,
.stApp [data-testid="stLinkButton"] a:active,
.stApp a[data-testid="stPageLink"]:active {
    transform: translateY(2px) scale(.992) !important;
    filter: brightness(.99);
    box-shadow:
        0 2px 0 rgba(100,128,163,.13),
        0 4px 9px rgba(36,65,103,.10),
        inset 0 2px 5px rgba(67,91,122,.13),
        inset 0 1px 1px rgba(255,255,255,.9) !important;
}

/* Keep disabled controls calm and clearly disabled */
.stApp button:disabled {
    opacity: .55 !important;
    cursor: not-allowed !important;
    filter: saturate(.65);
}

/* Keep movement tasteful and accessible */
@media (prefers-reduced-motion: reduce) {
    .block-container { animation-duration: 1.25s !important; }
    .stButton > button, .stDownloadButton > button, .stLinkButton > a {
        transition-duration: .18s !important;
    }
}



/* =========================================================
   SMARTPROPERTY AI — GLOBAL INTERACTIVE LIQUID GLASS POLISH
   Applies to charts, chart marks, cards, metrics, controls,
   tables, images, tabs, expanders and action surfaces.
   CSS-only: preserves Python/API/business logic.
========================================================= */
@keyframes sp-global-enter {
  from { opacity: 0; transform: translateY(12px) scale(.992); filter: blur(3px); }
  to   { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
}
@keyframes sp-glass-breathe {
  0%,100% { box-shadow: 0 10px 28px rgba(43,75,116,.08), inset 0 1px 1px rgba(255,255,255,.92); }
  50% { box-shadow: 0 14px 34px rgba(43,75,116,.12), 0 0 16px rgba(255,255,255,.40), inset 0 1px 1px #fff; }
}
@keyframes sp-chart-shine {
  0% { transform: translateX(-140%) skewX(-18deg); opacity: 0; }
  22% { opacity: .55; }
  65%,100% { transform: translateX(340%) skewX(-18deg); opacity: 0; }
}

/* Entrance animation for the visible app content */
.stApp .main .block-container { animation: sp-global-enter .8s cubic-bezier(.2,.75,.25,1) both; }

/* All visible glass cards and content surfaces become interactive */
[data-testid="stMetric"],
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"],
[data-testid="stDataFrame"],
[data-testid="stTable"],
[data-testid="stExpander"],
[data-testid="stAlert"],
[data-testid="stImage"],
[data-testid="stVideo"],
div[data-testid="stVerticalBlockBorderWrapper"]:has(> div),
.stTabs [data-baseweb="tab-list"],
.st-key-property-card-0, [class*="st-key-property-card-"] {
  position: relative;
  transition: transform .28s cubic-bezier(.2,.8,.2,1),
              box-shadow .28s ease, border-color .28s ease,
              background .28s ease, filter .28s ease !important;
}

/* Hover glow + lift across cards, charts, tables, images and metrics */
[data-testid="stMetric"]:hover,
[data-testid="stPlotlyChart"]:hover,
[data-testid="stVegaLiteChart"]:hover,
[data-testid="stArrowVegaLiteChart"]:hover,
[data-testid="stDataFrame"]:hover,
[data-testid="stTable"]:hover,
[data-testid="stExpander"]:hover,
[data-testid="stAlert"]:hover,
[data-testid="stImage"]:hover,
[data-testid="stVideo"]:hover,
div[data-testid="stVerticalBlockBorderWrapper"]:has(> div):hover {
  transform: translateY(-4px) scale(1.003);
  border-color: rgba(255,255,255,.98) !important;
  filter: saturate(1.035);
  box-shadow: 0 20px 44px rgba(42,76,121,.14),
              0 0 22px rgba(255,255,255,.68),
              inset 0 1px 1px rgba(255,255,255,1) !important;
}

/* Charts: stronger glass frame and soft light sweep on hover */
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
  overflow: hidden !important;
  border: 1px solid rgba(255,255,255,.86) !important;
  border-radius: 24px !important;
  background: linear-gradient(145deg, rgba(255,255,255,.40), rgba(235,243,251,.16)) !important;
  box-shadow: 0 12px 30px rgba(42,76,121,.075), inset 0 1px 1px rgba(255,255,255,.96) !important;
}
[data-testid="stPlotlyChart"]::after,
[data-testid="stVegaLiteChart"]::after,
[data-testid="stArrowVegaLiteChart"]::after {
  content: ""; position: absolute; z-index: 5; pointer-events: none;
  top: -10%; bottom: -10%; left: -55%; width: 30%;
  background: linear-gradient(100deg, transparent, rgba(255,255,255,.40), transparent);
  opacity: 0;
}
[data-testid="stPlotlyChart"]:hover::after,
[data-testid="stVegaLiteChart"]:hover::after,
[data-testid="stArrowVegaLiteChart"]:hover::after { animation: sp-chart-shine 1.05s ease-out; }

/* Plotly SVG marks (bars, pie slices, points, lines): hover = glow + slight pop */
.js-plotly-plot .plotly .bar,
.js-plotly-plot .plotly .slice,
.js-plotly-plot .plotly .point,
.js-plotly-plot .plotly .scatterlayer path,
.js-plotly-plot .plotly .scatterlayer circle,
.js-plotly-plot .plotly .pielayer path,
.js-plotly-plot .plotly .barlayer path {
  transition: filter .2s ease, opacity .2s ease, transform .2s ease !important;
  transform-box: fill-box;
  transform-origin: center;
}
.js-plotly-plot .plotly .bar:hover,
.js-plotly-plot .plotly .slice:hover,
.js-plotly-plot .plotly .point:hover,
.js-plotly-plot .plotly .scatterlayer path:hover,
.js-plotly-plot .plotly .scatterlayer circle:hover,
.js-plotly-plot .plotly .pielayer path:hover,
.js-plotly-plot .plotly .barlayer path:hover {
  filter: drop-shadow(0 0 7px rgba(92,164,235,.72)) brightness(1.08) !important;
  transform: scale(1.025);
}
.js-plotly-plot .plotly .hoverlayer { filter: drop-shadow(0 3px 10px rgba(45,85,135,.16)); }

/* Inputs, dropdowns, sliders, checkboxes and radio controls */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
[data-baseweb="select"] > div, [data-baseweb="input"] > div,
[data-baseweb="textarea"] > div, [data-testid="stSlider"],
[data-testid="stCheckbox"], [data-testid="stRadio"],
[data-testid="stMultiSelect"] {
  transition: box-shadow .22s ease, transform .22s ease, border-color .22s ease !important;
}
.stTextInput input:focus, .stNumberInput input:focus, .stTextArea textarea:focus,
[data-baseweb="select"] > div:focus-within, [data-baseweb="input"] > div:focus-within,
[data-baseweb="textarea"] > div:focus-within {
  border-color: rgba(105,165,225,.9) !important;
  box-shadow: 0 0 0 3px rgba(105,165,225,.15), 0 8px 22px rgba(55,105,165,.10),
              inset 0 1px 2px rgba(255,255,255,.95) !important;
  transform: translateY(-1px);
}

/* Tabs, expanders and navigation affordances */
.stTabs [data-baseweb="tab"] { transition: transform .2s ease, box-shadow .2s ease, background .2s ease !important; }
.stTabs [data-baseweb="tab"]:hover { transform: translateY(-2px); box-shadow: 0 7px 16px rgba(40,75,120,.10); }
[data-testid="stExpander"] summary:hover { background: rgba(255,255,255,.22); }

/* Sidebar links and interactive elements also receive subtle feedback */
section[data-testid="stSidebar"] button,
section[data-testid="stSidebar"] a,
section[data-testid="stSidebar"] [role="button"] {
  transition: transform .2s ease, box-shadow .2s ease, filter .2s ease !important;
}
section[data-testid="stSidebar"] button:hover,
section[data-testid="stSidebar"] a:hover,
section[data-testid="stSidebar"] [role="button"]:hover {
  transform: translateY(-2px);
  filter: drop-shadow(0 4px 8px rgba(54,93,140,.16));
}

/* Keep motion elegant and accessible */
@media (prefers-reduced-motion: reduce) {
  /* Do not globally cancel ambient motion; reduce its speed instead. */
  .stApp:before { animation-duration: 64s !important; opacity: .20 !important; }
  .stApp:after  { animation-duration: 82s !important; opacity: .16 !important; }
  .stApp .main .block-container { animation-duration: 1.25s !important; }
}



/* =========================================================
   SIGNATURE HERO — FLOATING 3D PROPERTY MEDALLION
   Inspired by the reference site's rotating metallic emblem.
========================================================= */
@keyframes sp-hero-reveal {
  0% { opacity: 0; transform: translateY(24px) scale(.94); filter: blur(8px); }
  70% { opacity: 1; filter: blur(0); }
  100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
}
@keyframes sp-medallion-float {
  0%,100% { transform: translateY(0) rotateZ(-8deg) rotateX(8deg); }
  50% { transform: translateY(-13px) rotateZ(5deg) rotateX(-5deg); }
}
@keyframes sp-medallion-spin {
  0% { transform: rotateY(0deg) rotateZ(-9deg); }
  50% { transform: rotateY(180deg) rotateZ(5deg); }
  100% { transform: rotateY(360deg) rotateZ(-9deg); }
}
@keyframes sp-medallion-glint {
  0%,100% { opacity: .18; transform: translateX(-120%) rotate(18deg); }
  45% { opacity: .75; }
  65% { opacity: .2; transform: translateX(150%) rotate(18deg); }
}
@keyframes sp-hero-halo {
  0%,100% { opacity: .42; transform: scale(.92); }
  50% { opacity: .78; transform: scale(1.08); }
}
.sp-signature-hero {
  position: relative;
  isolation: isolate;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: clamp(18px, 3vw, 42px);
  min-height: 188px;
  margin: 0 0 24px;
  padding: 26px 22px;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,.82);
  border-radius: 30px;
  background:
    radial-gradient(circle at 50% 42%, rgba(143,196,255,.28), transparent 34%),
    linear-gradient(125deg, rgba(255,255,255,.62), rgba(222,236,253,.30) 52%, rgba(241,235,255,.42));
  box-shadow: 0 18px 48px rgba(50,83,132,.10), inset 0 1px 1px rgba(255,255,255,.96);
  backdrop-filter: blur(26px) saturate(175%);
  -webkit-backdrop-filter: blur(26px) saturate(175%);
  animation: sp-hero-reveal 1.15s cubic-bezier(.18,.78,.25,1) both;
}
.sp-signature-hero::before {
  content: ""; position: absolute; z-index: -1;
  width: 240px; height: 240px; border-radius: 50%;
  background: radial-gradient(circle, rgba(108,174,255,.24), rgba(151,177,255,.08) 48%, transparent 72%);
  filter: blur(8px); animation: sp-hero-halo 5s ease-in-out infinite;
}
.sp-medallion-stage {
  position: relative; flex: 0 0 116px; width: 116px; height: 116px;
  display: grid; place-items: center; perspective: 700px;
}
.sp-medallion-shadow {
  position: absolute; bottom: -7px; width: 76px; height: 17px;
  border-radius: 50%; background: rgba(44,73,111,.22); filter: blur(9px);
  animation: sp-hero-halo 4s ease-in-out infinite;
}
.sp-medallion {
  position: relative; width: 94px; height: 94px; border-radius: 50%;
  display: grid; place-items: center; overflow: hidden;
  border: 1px solid rgba(255,255,255,.98);
  background: radial-gradient(circle at 31% 23%, #fff 0%, #e9f2fc 19%, #aabbd0 42%, #f9fcff 57%, #8198b5 76%, #edf5ff 100%);
  box-shadow: 0 15px 25px rgba(37,64,101,.23), 0 0 24px rgba(255,255,255,.72), inset 0 3px 5px rgba(255,255,255,.98), inset 0 -7px 12px rgba(54,79,112,.25);
  transform-style: preserve-3d;
  animation: sp-medallion-float 4.8s ease-in-out infinite, sp-medallion-spin 11s cubic-bezier(.45,.05,.55,.95) infinite;
}
.sp-medallion::before {
  content: ""; position: absolute; inset: 5px; border-radius: 50%;
  border: 1px solid rgba(255,255,255,.82);
  box-shadow: inset 0 1px 4px rgba(255,255,255,.9), 0 0 0 1px rgba(104,128,159,.14);
}
.sp-medallion::after {
  content: ""; position: absolute; top: -20%; bottom: -20%; left: -48%; width: 34%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,.88), transparent);
  filter: blur(1px); animation: sp-medallion-glint 4.2s ease-in-out infinite;
}
.sp-medallion svg { width: 51px; height: 51px; position: relative; z-index: 1; filter: drop-shadow(0 2px 2px rgba(35,59,88,.22)); }
.sp-hero-copy { min-width: 0; text-align: left; animation: sp-hero-reveal 1.35s .12s both; }
.sp-hero-eyebrow { margin: 0 0 5px; color: #5c7798; font-size: 10px; font-weight: 800; letter-spacing: .22em; text-transform: uppercase; }
.sp-hero-title { margin: 0; color: #183452; font-size: clamp(25px,4vw,39px); line-height: 1.05; font-weight: 850; letter-spacing: -.055em; }
.sp-hero-title span { color: #6288b5; }
.sp-hero-subtitle { margin: 9px 0 0; color: #637b97; font-size: 13px; letter-spacing: .015em; }
@media (max-width: 640px) {
  .sp-signature-hero { min-height: 160px; padding: 20px 14px; gap: 14px; border-radius: 23px; }
  .sp-medallion-stage { flex-basis: 88px; width: 88px; height: 88px; }
  .sp-medallion { width: 74px; height: 74px; }
  .sp-medallion svg { width: 41px; height: 41px; }
  .sp-hero-subtitle { font-size: 11px; }
}
@media (prefers-reduced-motion: reduce) {
  .sp-signature-hero, .sp-hero-copy, .sp-medallion, .sp-medallion-shadow,
  .sp-signature-hero::before, .sp-medallion::after { animation-duration: 12s !important; }
}


/* SMARTPROPERTY AI — seamless announcement marquee */
@keyframes sp-announcement-marquee {
  from { transform: translateX(0); }
  to   { transform: translateX(-50%); }
}
.sp-announcement-bar {
  position: relative;
  z-index: 999;
  width: 100%;
  height: 36px;
  margin: 0 0 14px;
  overflow: hidden;
  display: flex;
  align-items: center;
  background: linear-gradient(180deg, #101114 0%, #050608 100%);
  border: 1px solid rgba(255,255,255,.16);
  border-radius: 9px;
  box-shadow: 0 5px 18px rgba(10,20,35,.18),
              inset 0 1px 0 rgba(255,255,255,.13);
  color: #f7f9fc;
  -webkit-mask-image: linear-gradient(90deg, transparent 0, #000 2.5%, #000 97.5%, transparent 100%);
  mask-image: linear-gradient(90deg, transparent 0, #000 2.5%, #000 97.5%, transparent 100%);
}
.sp-announcement-track {
  display: flex;
  align-items: center;
  width: max-content;
  flex: 0 0 auto;
  animation: sp-announcement-marquee 42s linear infinite;
  will-change: transform;
}
.sp-announcement-bar:hover .sp-announcement-track {
  animation-play-state: paused;
}
.sp-announcement-group {
  display: flex;
  flex: 0 0 auto;
  align-items: center;
  white-space: nowrap;
}
.sp-announcement-item {
  display: inline-flex;
  align-items: center;
  gap: 22px;
  padding: 0 24px;
  color: rgba(250,252,255,.94);
  font-size: 11px;
  line-height: 1;
  font-weight: 750;
  letter-spacing: .105em;
  text-transform: uppercase;
}
.sp-announcement-dot {
  color: #8db9e8;
  font-size: 13px;
  text-shadow: 0 0 10px rgba(115,180,245,.72);
}
@media (max-width: 640px) {
  .sp-announcement-bar { height: 32px; margin-bottom: 10px; border-radius: 7px; }
  .sp-announcement-track { animation-duration: 34s; }
  .sp-announcement-item { gap: 14px; padding: 0 16px; font-size: 9px; letter-spacing: .08em; }
}
@media (prefers-reduced-motion: reduce) {
  .sp-announcement-track { animation-duration: 52s !important; }
  .sp-announcement-bar { overflow-x: hidden; }
}


/* APPLE-INSPIRED SYSTEM TYPOGRAPHY + TACTILE LIQUID GLASS CONTROLS */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700;750;800;850&display=swap');
:root {
  --sp-ink:#172b45;
  --sp-glass-edge:rgba(255,255,255,.88);
  --sp-glass-blue:rgba(107,164,226,.28);
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMarkdownContainer"],
.stApp, button, input, textarea, select, label, p, span, div {
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text",
  "Helvetica Neue",Inter,Arial,sans-serif !important;
  font-optical-sizing:auto;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}
button[kind], [data-testid="stBaseButton"], .stButton>button,
.stDownloadButton>button, [data-baseweb="select"]>div,
[data-testid="stNumberInput"] button, [data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input, [data-testid="stTextArea"] textarea,
[data-testid="stDateInput"] input, [data-testid="stMultiSelect"]>div,
[data-testid="stSelectbox"] [data-baseweb="select"]>div {
  border:1px solid rgba(255,255,255,.92) !important;
  border-radius:15px !important;
  background:linear-gradient(145deg,rgba(255,255,255,.84),rgba(224,238,255,.48)) !important;
  box-shadow:0 5px 0 rgba(119,151,190,.12),0 9px 22px rgba(48,84,132,.09),
             inset 0 1.5px 0 rgba(255,255,255,.98),
             inset 0 -1px 0 rgba(121,157,201,.12) !important;
  transition:transform .22s cubic-bezier(.2,.8,.2,1),box-shadow .22s ease,
             border-color .22s ease,filter .22s ease !important;
}
.stButton>button:hover,.stDownloadButton>button:hover,
button[kind]:hover,[data-testid="stBaseButton"]:hover {
  transform:translateY(-2px) !important;
  border-color:rgba(111,169,235,.75) !important;
  box-shadow:0 7px 0 rgba(91,137,193,.12),0 13px 27px rgba(44,111,194,.16),
             0 0 20px rgba(108,178,255,.20),
             inset 0 1.5px 0 #fff !important;
  filter:saturate(1.08);
}
.stButton>button:active,.stDownloadButton>button:active,
button[kind]:active,[data-testid="stBaseButton"]:active {
  transform:translateY(1px) scale(.985) !important;
  box-shadow:0 2px 0 rgba(91,137,193,.10),0 4px 10px rgba(44,111,194,.12),
             inset 0 2px 5px rgba(74,112,161,.12) !important;
}
[data-baseweb="select"]>div:hover,
[data-testid="stNumberInput"] button:hover {
  border-color:rgba(103,163,232,.82) !important;
  box-shadow:0 7px 18px rgba(44,111,194,.13),0 0 16px rgba(108,178,255,.16),
             inset 0 1px 0 #fff !important;
}
[data-testid="stVerticalBlockBorderWrapper"] {
  border-color:rgba(255,255,255,.86) !important;
  box-shadow:0 14px 35px rgba(49,86,135,.08),inset 0 1px 0 #fff !important;
  backdrop-filter:blur(24px) saturate(170%);
}
[data-testid="stPlotlyChart"], [data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"], [data-testid="stImage"],
[data-testid="stMetric"], [data-testid="stDataFrame"] {
  border-radius:18px;
  transition:transform .28s cubic-bezier(.2,.8,.2,1),filter .28s ease,
             box-shadow .28s ease;
}
[data-testid="stPlotlyChart"]:hover,[data-testid="stVegaLiteChart"]:hover,
[data-testid="stArrowVegaLiteChart"]:hover,[data-testid="stMetric"]:hover {
  transform:translateY(-3px);
  filter:drop-shadow(0 8px 15px rgba(58,125,204,.15));
}
@media(prefers-reduced-motion:reduce) {
  .stApp:before { animation-duration:64s !important; opacity:.20 !important; }
  .stApp:after { animation-duration:82s !important; opacity:.16 !important; }
  .stApp hr { animation-duration:28s !important; }
}



/* SMARTPROPERTY SIGNATURE MOTION LAYER — section-specific, lightweight */
:root{--sp-blue:#258fe8;--sp-cyan:#72d8ff;--sp-ease:cubic-bezier(.2,.75,.25,1)}
html,body,.stApp,.stApp button,.stApp input,.stApp textarea,.stApp select,
.stApp [data-testid="stMarkdownContainer"],.stApp [data-testid="stWidgetLabel"]{
 font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Arial,sans-serif!important;
 text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
.stApp{position:relative;isolation:isolate}
.stApp:before{content:"";position:fixed;z-index:0;inset:-18%;pointer-events:none;opacity:.38;filter:blur(38px);
 background:radial-gradient(ellipse at 16% 24%,rgba(83,177,255,.17),transparent 25%),radial-gradient(ellipse at 84% 38%,rgba(111,211,255,.13),transparent 26%),radial-gradient(ellipse at 52% 88%,rgba(118,145,255,.11),transparent 28%);animation:sp-ambient 26s ease-in-out infinite alternate}
.stApp [data-testid="stAppViewContainer"],.stApp [data-testid="stHeader"],.stApp .block-container{position:relative;z-index:1}
@keyframes sp-ambient{0%{transform:translate3d(-1%,-1%,0) scale(.99)}100%{transform:translate3d(1.3%,1.5%,0) scale(1.035)}}
@keyframes sp-arrive{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.stApp .block-container{animation:sp-arrive .65s var(--sp-ease) both}
.stApp h2,.stApp h3{transition:color .35s ease,text-shadow .35s ease}
.stApp h2:hover,.stApp h3:hover{color:#245b91!important;text-shadow:0 3px 18px rgba(78,158,226,.13)}
/* Form controls: cool focus halo */
.stApp input,.stApp textarea,.stApp [data-baseweb="select"]>div,.stApp [data-testid="stNumberInput"] button{transition:border-color .25s ease,box-shadow .28s ease,background .28s ease,transform .28s ease!important}
.stApp input:focus,.stApp textarea:focus,.stApp [data-baseweb="select"]:focus-within>div{border-color:rgba(68,157,235,.76)!important;box-shadow:0 0 0 3px rgba(76,165,245,.13),0 8px 22px rgba(53,127,199,.10),inset 0 1px 1px white!important}
/* Raised glass buttons with a moving specular highlight */
.stApp .stButton>button,.stApp .stDownloadButton>button,.stApp .stLinkButton>a,.stApp [data-testid="stFormSubmitButton"] button{position:relative!important;isolation:isolate;overflow:hidden!important;transform:translateZ(0);box-shadow:0 5px 0 rgba(109,145,183,.13),0 10px 23px rgba(45,104,166,.10),inset 0 1.5px 0 rgba(255,255,255,.98),inset 0 -1px 0 rgba(102,151,201,.14)!important;transition:transform .24s var(--sp-ease),box-shadow .28s ease,border-color .28s ease!important}
.stApp .stButton>button:before,.stApp .stDownloadButton>button:before,.stApp .stLinkButton>a:before,.stApp [data-testid="stFormSubmitButton"] button:before{content:"";position:absolute;z-index:-1;top:-45%;left:-80%;width:48%;height:190%;pointer-events:none;transform:skewX(-22deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.72),transparent);transition:left .72s var(--sp-ease)}
.stApp .stButton>button:hover,.stApp .stDownloadButton>button:hover,.stApp .stLinkButton>a:hover,.stApp [data-testid="stFormSubmitButton"] button:hover{transform:translateY(-3px)!important;border-color:rgba(113,184,241,.82)!important;box-shadow:0 7px 0 rgba(109,145,183,.10),0 17px 32px rgba(40,119,193,.17),0 0 22px rgba(109,196,255,.17),inset 0 1.5px 0 white!important}
.stApp .stButton>button:hover:before,.stApp .stDownloadButton>button:hover:before,.stApp .stLinkButton>a:hover:before,.stApp [data-testid="stFormSubmitButton"] button:hover:before{left:140%}
.stApp .stButton>button:active,.stApp .stDownloadButton>button:active,.stApp .stLinkButton>a:active,.stApp [data-testid="stFormSubmitButton"] button:active{transform:translateY(1px) scale(.985)!important;box-shadow:0 2px 7px rgba(45,104,166,.14),inset 0 2px 5px rgba(64,112,163,.12)!important}
/* KPI tiles: buoyant depth */
.stApp [data-testid="stMetric"]{transform:translateZ(0);transition:transform .38s var(--sp-ease),box-shadow .38s ease,border-color .38s ease!important}
.stApp [data-testid="stMetric"]:hover{transform:perspective(900px) translateY(-5px) rotateX(1deg)!important;border-color:rgba(120,192,247,.76)!important;box-shadow:0 20px 42px rgba(44,115,183,.14),0 0 24px rgba(101,190,255,.16),inset 0 1px 2px white!important}
/* Charts: hover glow, restrained lift */
.stApp [data-testid="stPlotlyChart"],.stApp [data-testid="stVegaLiteChart"],.stApp [data-testid="stArrowVegaLiteChart"]{position:relative;transform:translateZ(0);transition:transform .42s var(--sp-ease),box-shadow .42s ease,border-color .42s ease!important}
.stApp [data-testid="stPlotlyChart"]:hover,.stApp [data-testid="stVegaLiteChart"]:hover,.stApp [data-testid="stArrowVegaLiteChart"]:hover{transform:translateY(-4px) scale(1.003);border-color:rgba(105,185,244,.76)!important;box-shadow:0 19px 42px rgba(42,111,177,.12),0 0 26px rgba(89,181,255,.16),inset 0 1px 2px white!important}
/* Expanders and bordered content: glass edge light */
.stApp [data-testid="stExpander"],.stApp [data-testid="stVerticalBlockBorderWrapper"]{transition:border-color .34s ease,box-shadow .34s ease,transform .34s var(--sp-ease)!important}
.stApp [data-testid="stExpander"]:hover{border-color:rgba(116,187,241,.7)!important;box-shadow:0 13px 30px rgba(45,112,179,.10),inset 0 1px 1px white!important}
/* Property imagery: slow cinematic zoom on hover */
.stApp [data-testid="stImage"] img{transition:transform .75s var(--sp-ease),filter .75s ease!important}
.stApp [data-testid="stImage"]:hover img{transform:scale(1.025);filter:saturate(1.055)}
.stApp iframe{border-radius:22px}
@media(prefers-reduced-motion:reduce){
  .stApp:before{animation-duration:64s!important;opacity:.20!important}
  .stApp:after{animation-duration:82s!important;opacity:.16!important}
  .stApp .block-container{animation-duration:1.25s!important}
}



/* =========================================================
   INDIA PROPERTY SEARCH — FULL 3D LIQUID GLASS SECTION
   Scoped to the bordered search container that hosts the
   voice component iframe and all property search controls.
========================================================= */
@keyframes sp-search-section-enter {
  0% { opacity:0; transform:translateY(18px) scale(.988); filter:blur(5px); }
  100% { opacity:1; transform:translateY(0) scale(1); filter:blur(0); }
}
@keyframes sp-search-card-enter {
  0% { opacity:0; transform:translateY(13px) scale(.985); }
  100% { opacity:1; transform:translateY(0) scale(1); }
}
@keyframes sp-search-glow-breathe {
  0%,100% { box-shadow:0 18px 42px rgba(49,83,128,.10), inset 0 1px 1px rgba(255,255,255,.98), inset 0 -2px 5px rgba(91,132,181,.07); }
  50% { box-shadow:0 22px 48px rgba(49,83,128,.15), 0 0 24px rgba(157,203,255,.22), inset 0 1px 1px #fff, inset 0 -2px 5px rgba(91,132,181,.07); }
}
@keyframes sp-search-light-sweep {
  0% { transform:translateX(-160%) skewX(-20deg); opacity:0; }
  20% { opacity:.7; }
  58%,100% { transform:translateX(360%) skewX(-20deg); opacity:0; }
}

/* The outer search panel: layered translucent glass with a soft rim */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) {
  position:relative !important;
  overflow:hidden !important;
  isolation:isolate;
  border:1px solid rgba(255,255,255,.94) !important;
  border-radius:30px !important;
  background:linear-gradient(135deg,rgba(255,255,255,.58),rgba(239,247,255,.34) 48%,rgba(226,235,255,.40)) !important;
  box-shadow:0 22px 55px rgba(47,79,122,.12),0 0 0 1px rgba(255,255,255,.35),inset 0 2px 2px #fff,inset 0 -8px 22px rgba(100,139,187,.08) !important;
  backdrop-filter:blur(34px) saturate(190%) !important;
  -webkit-backdrop-filter:blur(34px) saturate(190%) !important;
  animation:sp-search-section-enter .95s cubic-bezier(.2,.78,.22,1) both;
  transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s ease,border-color .35s ease !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe):hover {
  transform:translateY(-3px);
  border-color:rgba(255,255,255,1) !important;
  box-shadow:0 28px 64px rgba(47,79,122,.17),0 0 30px rgba(151,201,255,.23),inset 0 2px 2px #fff !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe)::after {
  content:"";position:absolute;z-index:0;inset:0;pointer-events:none;border-radius:inherit;
  background:linear-gradient(115deg,rgba(255,255,255,.42),transparent 23%,transparent 72%,rgba(255,255,255,.25));
  opacity:.72;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) > div { position:relative;z-index:1;background:transparent !important; }

/* Voice component frame gets its own floating glass capsule */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) iframe {
  border:1px solid rgba(255,255,255,.75) !important;
  border-radius:22px !important;
  filter:drop-shadow(0 10px 18px rgba(48,78,119,.08));
  transition:filter .3s ease,transform .3s ease !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) iframe:hover {
  filter:drop-shadow(0 14px 22px rgba(65,111,170,.16));
}

/* Search labels: slightly stronger, crisp and premium */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) label {
  color:#29496d !important;
  font-weight:680 !important;
  letter-spacing:-.012em;
  transition:color .22s ease,text-shadow .22s ease;
}

/* Location, budget and all select fields */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stTextInput"] input,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stNumberInput"] input,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-baseweb="select"] > div,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-baseweb="input"] > div {
  min-height:46px;
  border:1px solid rgba(255,255,255,.98) !important;
  border-radius:16px !important;
  background:linear-gradient(145deg,rgba(255,255,255,.84),rgba(235,244,255,.56)) !important;
  box-shadow:0 4px 0 rgba(100,130,168,.09),0 9px 20px rgba(45,75,115,.075),inset 0 1.5px 1px #fff,inset 0 -2px 4px rgba(91,132,181,.08) !important;
  backdrop-filter:blur(22px) saturate(175%) !important;
  -webkit-backdrop-filter:blur(22px) saturate(175%) !important;
  transition:transform .24s cubic-bezier(.2,.8,.2,1),box-shadow .24s ease,border-color .24s ease,background .24s ease !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stTextInput"]:hover input,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stNumberInput"]:hover input,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-baseweb="select"]:hover > div {
  transform:translateY(-2px);
  border-color:#fff !important;
  box-shadow:0 6px 0 rgba(100,130,168,.08),0 14px 25px rgba(45,75,115,.13),0 0 15px rgba(174,211,255,.18),inset 0 1.5px 1px #fff !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) input:focus,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-baseweb="select"]:focus-within > div {
  border-color:rgba(103,157,224,.95) !important;
  box-shadow:0 0 0 4px rgba(105,165,230,.15),0 12px 25px rgba(48,99,158,.12),inset 0 1px 2px #fff !important;
  transform:translateY(-1px);
}

/* Budget +/- controls and dropdown affordances */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stNumberInput"] button,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stSelectbox"] button {
  border:1px solid rgba(255,255,255,.98) !important;
  border-radius:13px !important;
  background:linear-gradient(145deg,#fff,rgba(218,234,252,.82)) !important;
  box-shadow:0 4px 0 rgba(88,119,158,.12),0 7px 14px rgba(42,72,112,.10),inset 0 1px 1px #fff !important;
  transition:transform .2s ease,box-shadow .2s ease !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stNumberInput"] button:hover,
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stSelectbox"] button:hover { transform:translateY(-2px);box-shadow:0 6px 0 rgba(88,119,158,.09),0 11px 18px rgba(42,72,112,.15),0 0 13px rgba(164,205,255,.22) !important; }
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stNumberInput"] button:active { transform:translateY(2px) scale(.97); }

/* Search CTA: elevated glass slab with a moving specular highlight */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) .st-key-run_unified_property_search button {
  position:relative;overflow:hidden;isolation:isolate;
  min-height:58px !important;border:1px solid rgba(255,255,255,1) !important;border-radius:19px !important;
  background:linear-gradient(150deg,rgba(255,255,255,.98),rgba(231,243,255,.88) 52%,rgba(199,222,248,.82)) !important;
  color:#173e69 !important;font-weight:780 !important;letter-spacing:-.01em;
  box-shadow:0 6px 0 rgba(91,126,168,.19),0 14px 28px rgba(44,82,132,.15),0 0 0 1px rgba(255,255,255,.55),inset 0 2px 2px #fff,inset 0 -3px 5px rgba(80,126,181,.13) !important;
  transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s ease,filter .25s ease !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) .st-key-run_unified_property_search button::after {
  content:"";position:absolute;z-index:2;top:-20%;bottom:-20%;left:-45%;width:30%;pointer-events:none;
  background:linear-gradient(100deg,transparent,rgba(255,255,255,.88),transparent);transform:translateX(-160%) skewX(-20deg);
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) .st-key-run_unified_property_search button:hover {
  transform:translateY(-4px) perspective(850px) rotateX(2deg) !important;filter:saturate(1.1) brightness(1.02);
  box-shadow:0 9px 0 rgba(91,126,168,.15),0 21px 38px rgba(44,82,132,.21),0 0 25px rgba(164,208,255,.30),inset 0 2px 2px #fff !important;
}
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) .st-key-run_unified_property_search button:hover::after { animation:sp-search-light-sweep 1s ease-out; }
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) .st-key-run_unified_property_search button:active { transform:translateY(3px) scale(.992) !important;box-shadow:0 2px 0 rgba(91,126,168,.14),0 5px 10px rgba(44,82,132,.12),inset 0 3px 7px rgba(80,126,181,.16) !important; }

/* The first-level columns and helper text arrive with a gentle stagger */
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stHorizontalBlock"] { animation:sp-search-card-enter .7s cubic-bezier(.2,.75,.25,1) both; }
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stHorizontalBlock"]:nth-of-type(2) { animation-delay:.08s; }
.stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) [data-testid="stHorizontalBlock"]:nth-of-type(3) { animation-delay:.15s; }

@media(prefers-reduced-motion:reduce) {
  .stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe),
  .stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) *,
  .stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) *::before,
  .stApp div[data-testid="stVerticalBlockBorderWrapper"]:has(iframe) *::after {
    animation-duration: 14s !important;
    transition-duration: .22s !important;
  }
}

</style>
""", unsafe_allow_html=True)

# Global animated glass environment — additive CSS only; app logic remains unchanged.
st.markdown(r"""<style>

/* ================================================================
   SMARTPROPERTY AI — FULL-PAGE 3D AMBIENT MOTION SYSTEM
   Additive layer: preserves all existing app features and animations.
   Four visual languages: floating glass orbs, liquid waves,
   orbital rings and a luminous AI energy sphere.
   Performance: animate transforms/opacity only; no canvas loop,
   no JavaScript animation timer, no continuous box-shadow repaint.
================================================================ */
.stApp {
    position: relative !important;
    isolation: isolate !important;
    --sp-motion-blue: rgba(67, 151, 232, .22);
    --sp-motion-cyan: rgba(103, 213, 255, .20);
    --sp-motion-violet: rgba(147, 166, 255, .12);
}

/* Main atmospheric energy field. The blur is static; only transform moves. */
.stApp::before {
    content: "";
    position: fixed;
    z-index: 0;
    pointer-events: none;
    inset: -18vmax;
    opacity: .44;
    background:
        radial-gradient(circle at 17% 24%,
            rgba(255,255,255,.82) 0 2px,
            rgba(107,190,255,.26) 3px 7px,
            rgba(89,165,239,.10) 8px 24px,
            transparent 25px),
        radial-gradient(circle at 79% 31%,
            rgba(255,255,255,.76) 0 2px,
            rgba(112,202,255,.24) 3px 8px,
            rgba(87,151,238,.10) 9px 28px,
            transparent 29px),
        radial-gradient(circle at 72% 78%,
            rgba(255,255,255,.72) 0 2px,
            rgba(130,176,255,.18) 3px 9px,
            rgba(105,143,236,.08) 10px 32px,
            transparent 33px),
        radial-gradient(ellipse at 18% 78%,
            rgba(104,190,255,.18), transparent 28%),
        radial-gradient(ellipse at 83% 58%,
            rgba(133,179,255,.16), transparent 30%),
        radial-gradient(ellipse at 50% 12%,
            rgba(255,255,255,.46), transparent 34%);
    filter: blur(17px);
    transform: translate3d(-1.2%, -1%, 0) scale(1);
    transform-origin: 50% 50%;
    will-change: transform;
    backface-visibility: hidden;
    animation: sp-fullpage-atmosphere 34s cubic-bezier(.45,.05,.55,.95) infinite alternate;
}

/* Orbital glass rings + liquid contour field + translucent energy core. */
.stApp::after {
    content: "";
    position: fixed;
    z-index: 0;
    pointer-events: none;
    inset: -12vmax;
    opacity: .34;
    background-image:
        /* Floating orb highlights */
        radial-gradient(circle at 13% 43%,
            rgba(255,255,255,.78) 0 2px,
            rgba(119,204,255,.26) 3px 5px,
            transparent 6px 28px),
        radial-gradient(circle at 86% 18%,
            rgba(255,255,255,.72) 0 2px,
            rgba(113,191,255,.22) 3px 6px,
            transparent 7px 34px),
        radial-gradient(circle at 75% 82%,
            rgba(255,255,255,.70) 0 2px,
            rgba(145,175,255,.18) 3px 7px,
            transparent 8px 38px),
        /* AI energy sphere: layered specular highlight and blue core */
        radial-gradient(circle at 50% 48%,
            rgba(255,255,255,.78) 0 1.5%,
            rgba(196,239,255,.42) 2.2%,
            rgba(92,184,255,.18) 5.5%,
            rgba(65,128,229,.08) 8.5%,
            transparent 12%),
        /* Orbital rings */
        radial-gradient(ellipse at 50% 48%,
            transparent 0 18.5%,
            rgba(255,255,255,.28) 18.7% 18.9%,
            transparent 19.1% 22.5%,
            rgba(86,166,245,.20) 22.7% 22.9%,
            transparent 23.1% 29%),
        /* Flowing liquid-glass contour waves */
        repeating-radial-gradient(ellipse at 52% 112%,
            transparent 0 36px,
            rgba(255,255,255,.17) 37px 38px,
            rgba(102,177,244,.10) 39px 40px,
            transparent 41px 67px),
        linear-gradient(118deg,
            transparent 28%,
            rgba(255,255,255,.10) 48%,
            transparent 66%);
    background-repeat: no-repeat;
    background-size: 100% 100%;
    transform: translate3d(0, 0, 0) rotateZ(-1deg);
    transform-origin: 50% 50%;
    will-change: transform;
    backface-visibility: hidden;
    animation: sp-fullpage-orbit 58s linear infinite;
}

/* Keep every real Streamlit control and section above the decorative layers. */
.stApp [data-testid="stAppViewContainer"],
.stApp [data-testid="stHeader"],
.stApp [data-testid="stToolbar"],
.stApp .block-container {
    position: relative;
    z-index: 1;
}

/* Animated glass-light divider: adds motion in the natural gaps between features. */
.stApp hr {
    height: 1px !important;
    border: 0 !important;
    opacity: .72;
    background: linear-gradient(
        90deg,
        transparent 0%,
        rgba(255,255,255,.90) 18%,
        rgba(107,178,242,.52) 42%,
        rgba(255,255,255,.92) 58%,
        rgba(124,190,247,.34) 78%,
        transparent 100%
    ) !important;
    background-size: 220% 100% !important;
    animation: sp-divider-glide 18s linear infinite;
}

/* Subtle glass lift only on hover; no perpetual layout movement. */
.stApp [data-testid="stMetric"],
.stApp [data-testid="stPlotlyChart"],
.stApp [data-testid="stVegaLiteChart"],
.stApp [data-testid="stArrowVegaLiteChart"],
.stApp [data-testid="stDataFrame"] {
    backface-visibility: hidden;
    transform: translateZ(0);
}

/* Prevent the fixed ambient layer from changing hit-testing or text selection. */
.stApp::before,
.stApp::after {
    user-select: none;
    -webkit-user-select: none;
}

/* GPU-friendly motion keyframes: transform and opacity only. */
@keyframes sp-fullpage-atmosphere {
    0%   { transform: translate3d(-1.2%, -1%, 0) scale(1); }
    50%  { transform: translate3d(1.0%, .6%, 0) scale(1.018); }
    100% { transform: translate3d(-.3%, 1.4%, 0) scale(1.035); }
}
@keyframes sp-fullpage-orbit {
    0%   { transform: translate3d(0, 0, 0) rotateZ(-1deg); }
    50%  { transform: translate3d(.7%, -.5%, 0) rotateZ(1deg); }
    100% { transform: translate3d(0, 0, 0) rotateZ(-1deg); }
}
@keyframes sp-divider-glide {
    from { background-position: 100% 50%; }
    to   { background-position: -120% 50%; }
}

/* Keep the ambient animation visible but slower for reduced-motion systems. */
@media (prefers-reduced-motion: reduce) {
    .stApp::before { animation-duration: 64s !important; opacity: .20 !important; }
    .stApp::after  { animation-duration: 82s !important; opacity: .16 !important; }
    .stApp hr      { animation-duration: 30s !important; }
}

@media (max-width: 768px) {
    .stApp::before { opacity: .30; filter: blur(13px); }
    .stApp::after  { opacity: .22; }
    .stApp hr      { animation-duration: 24s; }
}

@media (max-width: 480px) {
    .stApp::before { opacity: .23; }
    .stApp::after  { opacity: .16; }
}
</style>""", unsafe_allow_html=True)


# Unified blue-silver landing + dashboard skin.
_sp_landing_skin = Path(__file__).with_name("landing-blue.css")
if _sp_landing_skin.is_file():
    st.markdown("<style>" + _sp_landing_skin.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)

# Landing screen — visual layer only; dashboard logic remains below.
if not st.session_state.get("smartproperty_landing_entered", False):
    _landing_css = Path(__file__).with_name("landing-blue.css")
    if _landing_css.is_file():
        st.markdown("<style>" + _landing_css.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)
    st.markdown("""
    <section class="sp-landing" aria-label="SmartProperty AI welcome">
      <div class="sp-orbit sp-orbit-one"></div><div class="sp-orbit sp-orbit-two"></div>
      <div class="sp-landing-copy">
        <div class="sp-kicker">◆ &nbsp; SMARTPROPERTY AI</div>
        <h1>Find your place<br><span>to call home.</span></h1>
        <p>Discover properties, explore AI insights and make smarter real estate decisions.</p>
        <div class="sp-tags"><span>AI powered</span><span>Property discovery</span></div>
      </div>
      <div class="sp-house" aria-hidden="true">
        <svg viewBox="0 0 560 400" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="wall" x2=".8" y2="1"><stop stop-color="#f7fbff"/><stop offset=".5" stop-color="#b5c7d8"/><stop offset="1" stop-color="#627d98"/></linearGradient>
            <linearGradient id="roof" x2="1" y2="1"><stop stop-color="#f5fbff"/><stop offset=".4" stop-color="#9cb4cb"/><stop offset="1" stop-color="#425c77"/></linearGradient>
            <linearGradient id="glass" x2="1" y2="1"><stop stop-color="#e6f8ff"/><stop offset=".35" stop-color="#83b7d7"/><stop offset=".65" stop-color="#3c6487"/><stop offset="1" stop-color="#a6c9df"/></linearGradient>
            <radialGradient id="halo"><stop stop-color="#9bdcff" stop-opacity=".65"/><stop offset="1" stop-color="#8bc5ff" stop-opacity="0"/></radialGradient>
            <filter id="shadow"><feGaussianBlur stdDeviation="12"/></filter>
          </defs>
          <ellipse cx="290" cy="202" rx="250" ry="190" fill="url(#halo)"/>
          <ellipse cx="282" cy="343" rx="207" ry="25" fill="#142c47" opacity=".35" filter="url(#shadow)"/>
          <path d="M66 300 282 222 502 291 289 374Z" fill="#a6c1d6" opacity=".65"/>
          <path d="M66 300 289 374 502 291 502 303 289 387 66 313Z" fill="#68849e"/>
          <path d="M125 184 290 230 290 326 125 277Z" fill="url(#wall)"/>
          <path d="M290 230 439 173 439 271 290 326Z" fill="#91a9bd"/>
          <path d="M113 178 269 105 454 165 292 237Z" fill="url(#roof)" stroke="#e4f3ff" stroke-width="2"/>
          <path d="M113 178 292 237 454 165 454 176 292 249 113 190Z" fill="#68849e"/>
          <path d="M191 124 292 155 292 213 191 181Z" fill="url(#wall)"/>
          <path d="M292 155 386 115 386 173 292 213Z" fill="#91a9bd"/>
          <path d="M178 120 280 74 400 109 294 160Z" fill="url(#roof)" stroke="#eff9ff" stroke-width="2"/>
          <path d="M178 120 294 160 400 109 400 118 294 169 178 130Z" fill="#718ca6"/>
          <g fill="url(#glass)" stroke="#e1f0fb" stroke-width="4">
            <path d="M143 205 184 217 184 275 143 262Z"/><path d="M197 222 239 234 239 291 197 278Z"/>
            <path d="M308 245 353 228 353 287 308 305Z"/><path d="M365 223 420 202 420 259 365 281Z"/>
            <path d="M207 142 245 154 245 187 207 175Z"/><path d="M307 169 369 143 369 176 307 201Z"/>
          </g>
          <g stroke="#e5f4ff" stroke-width="2" opacity=".85"><path d="M164 211v57M218 228v57M331 237v59M392 213v57M338 156v33"/></g>
          <path d="M248 239 279 248 279 318 248 309Z" fill="#526e88" stroke="#e3f0fa" stroke-width="3"/>
          <path d="M241 311 281 323 303 315 263 303Z" fill="#e0edf5"/>
          <path d="M85 284 95 244 106 285Z M452 273 465 220 478 273Z" fill="#70949c"/>
        </svg>
      </div>
    </section>
    """, unsafe_allow_html=True)
    if st.button("Explore SmartProperty AI  →", key="sp_enter_home", use_container_width=True):
        st.session_state["smartproperty_landing_entered"] = True
        st.session_state["_sp_initial_tab"] = 0
        st.rerun()
    st.stop()

BASE_DIR = Path(__file__).parent

# Browser-native voice features. No paid speech API or extra Python package is required.
_smartproperty_voice = st.components.v1.declare_component(
    "smartproperty_voice_v2",
    path=str(BASE_DIR / "voice_component")
)
# Support the normal project path and the CSV filename uploaded for this update.
DATA_CANDIDATES = [
    BASE_DIR / "data" / "properties.csv",
    BASE_DIR / "properties.csv",
    BASE_DIR / "properties-3.csv",
]
DATA_FILE = next((path for path in DATA_CANDIDATES if path.is_file()), DATA_CANDIDATES[0])

SQUAREYARDS_MCP_URL = "https://sy-mcp.squareyards.com/mcp/external"


def _devanagari_location_to_latin(value):
    """Transliterate Hindi/Marathi Devanagari location text into API-friendly Latin text.

    This is a script normalizer, not a city whitelist: unknown city and locality names
    are transliterated too, so new locations do not need individual aliases.
    """
    text = str(value or "").strip()
    if not text or not re.search(r"[\u0900-\u097f]", text):
        return text

    independent_vowels = {
        "अ": "a", "आ": "aa", "इ": "i", "ई": "ii", "उ": "u", "ऊ": "uu",
        "ऋ": "ri", "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au",
    }
    consonants = {
        "क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "ng",
        "च": "ch", "छ": "chh", "ज": "j", "झ": "jh", "ञ": "ny",
        "ट": "t", "ठ": "th", "ड": "d", "ढ": "dh", "ण": "n",
        "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
        "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m",
        "य": "y", "र": "r", "ल": "l", "व": "v", "श": "sh",
        "ष": "sh", "स": "s", "ह": "h", "ळ": "l",
        "क़": "q", "ख़": "kh", "ग़": "gh", "ज़": "z", "ड़": "r", "ढ़": "rh",
    }
    vowel_signs = {
        "ा": "aa", "ि": "i", "ी": "ii", "ु": "u", "ू": "uu",
        "ृ": "ri", "े": "e", "ै": "ai", "ो": "o", "ौ": "au",
    }
    virama = "्"
    output = []
    i = 0
    while i < len(text):
        char = text[i]
        if char in consonants:
            output.append(consonants[char])
            if i + 1 < len(text) and text[i + 1] in vowel_signs:
                output.append(vowel_signs[text[i + 1]])
                i += 1
            elif i + 1 < len(text) and text[i + 1] == virama:
                i += 1
            else:
                output.append("a")
        elif char in independent_vowels:
            output.append(independent_vowels[char])
        elif char in ("ं", "ँ"):
            output.append("n")
        elif char == "ः":
            output.append("h")
        elif char == "़":
            pass
        elif char in vowel_signs or char == virama:
            pass
        else:
            output.append(char)
        i += 1

    result = "".join(output)
    # Common Hindi/Marathi orthographic schwa patterns in place names.
    result = re.sub(r"ra(?=gh)", "r", result, flags=re.IGNORECASE)
    # A final inherent 'a' is not pronounced in most Hindi/Marathi place names.
    result = re.sub(r"a(?=[\s,./-]*$)", "", result, flags=re.IGNORECASE)
    # Collapse long-vowel spellings into the familiar English place-name form.
    result = re.sub(r"aa", "a", result, flags=re.IGNORECASE)
    result = re.sub(r"ii", "i", result, flags=re.IGNORECASE)
    result = re.sub(r"uu", "u", result, flags=re.IGNORECASE)
    return result


def normalize_squareyards_location(value):
    """Normalize English, Hindi and Marathi city/locality names for property APIs."""
    raw = str(value or "").strip()
    if not raw:
        return raw
    aliases = {
        "benguluru": "Bengaluru",
        "bangalore": "Bengaluru",
        "bengaluru": "Bengaluru",
        "gurgaon": "Gurugram",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "madras": "Chennai",
        "calcutta": "Kolkata",
        "laddakh": "Ladakh", "ladakh": "Ladakh",
        "vashi": "Vashi", "वाशी": "Vashi",
        "खारघर": "Kharghar", "kharghar": "Kharghar",
        "नागपूर": "Nagpur", "नागपुर": "Nagpur",
        "मुंबई": "Mumbai", "मुम्बई": "Mumbai",
        "पुणे": "Pune", "पुने": "Pune",
        "ठाणे": "Thane", "ठाण": "Thane",
        "नाशिक": "Nashik", "नासिक": "Nashik",
        "कल्याण": "Kalyan", "डोंबिवली": "Dombivli",
        "पनवेल": "Panvel", "नवी मुंबई": "Navi Mumbai",
        "औरंगाबाद": "Aurangabad", "छत्रपती संभाजीनगर": "Chhatrapati Sambhajinagar",
        "सोलापूर": "Solapur", "कोल्हापूर": "Kolhapur",
        "अमरावती": "Amravati", "अकोला": "Akola",
        "सांगली": "Sangli", "सातारा": "Satara",
        "अहमदनगर": "Ahmednagar", "अहिल्यानगर": "Ahilyanagar",
        "नागपूर शहर": "Nagpur", "बेंगळुरू": "Bengaluru",
        "दिल्ली": "Delhi", "हैदराबाद": "Hyderabad", "चेन्नई": "Chennai",
        "कोलकाता": "Kolkata", "अहमदाबाद": "Ahmedabad", "जयपूर": "Jaipur",
        "लखनऊ": "Lucknow", "इंदौर": "Indore", "भोपाळ": "Bhopal",
    }
    folded = raw.casefold()
    if folded in aliases:
        return aliases[folded]
    transliterated = _devanagari_location_to_latin(raw)
    if transliterated != raw:
        transliterated = " ".join(part.capitalize() for part in transliterated.split())
        # Common transliteration spelling variants, not a city whitelist.
        transliteration_aliases = {"Laddakh": "Ladakh"}
        return transliteration_aliases.get(transliterated, transliterated)
    return raw


# ==========================================
# SMARTPROPERTY AI — FREE BROWSER VOICE SUITE
# ==========================================

def _voice_amount_to_lakh(raw_value, unit=""):
    """Convert spoken Indian budget amounts to the app's ₹ lakh unit."""
    try:
        value = float(str(raw_value).replace(",", ""))
    except (TypeError, ValueError):
        return None
    unit = str(unit or "").casefold()
    if unit.startswith(("crore", "cr", "करोड़", "कोटी")):
        return value * 100
    if unit.startswith(("lakh", "lac", "l", "लाख")):
        return value
    return value / 100000 if value >= 100000 else value


def _parse_voice_property_search(transcript):
    """Parse voice search text without restricting locations to a hard-coded city list.

    The resulting location is passed into the same Square Yards search flow used by
    the typed location field. Provider coverage still determines whether listings exist.
    """
    text = re.sub(r"\s+", " ", str(transcript or "").strip().casefold())
    parsed = {}
    if not text:
        return parsed

    # Normalize common spoken number words for BHK and budget extraction.
    number_words = {
        "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
        "six": "6", "seven": "7", "eight": "8", "nine": "9",
    }
    for word, digit in number_words.items():
        text = re.sub(rf"\b{word}\b", digit, text)

    bhk_match = re.search(r"\b([1-5])\s*(?:bhk|bedrooms?|beds?)\b", text)
    if bhk_match:
        parsed["bedrooms"] = bhk_match.group(1)

    if re.search(r"\b(rent|rental|lease|to let)\b|किराये|किराए|भाड्याने|भाडे", text):
        parsed["transaction"] = "For rent"
    elif re.search(r"\b(buy|purchase|sale|sell|for sale)\b|खरेदी|विकत", text):
        parsed["transaction"] = "For sale"

    amount_pattern = r"([\d,]+(?:\.\d+)?)\s*(crores?|cr|lakhs?|lacs?|lac|l|लाख|करोड़|कोटी)?"
    between_match = re.search(
        rf"\bbetween\s+{amount_pattern}\s+and\s+{amount_pattern}", text
    )
    if between_match:
        first_unit = between_match.group(2) or between_match.group(4) or ""
        second_unit = between_match.group(4) or first_unit
        minimum = _voice_amount_to_lakh(between_match.group(1), first_unit)
        maximum = _voice_amount_to_lakh(between_match.group(3), second_unit)
        if minimum is not None and maximum is not None:
            parsed["min_budget"] = int(minimum)
            parsed["max_budget"] = int(maximum)
    else:
        under_match = re.search(
            rf"\b(?:under|below|less than|maximum|max|up to|upto)\s+{amount_pattern}", text
        )
        over_match = re.search(
            rf"\b(?:above|over|more than|minimum|min|at least)\s+{amount_pattern}", text
        )
        budget_match = re.search(
            rf"\b(?:budget|around|approximately)\s+{amount_pattern}", text
        )
        if under_match:
            value = _voice_amount_to_lakh(under_match.group(1), under_match.group(2))
            if value is not None:
                parsed["max_budget"] = int(value)
        else:
            local_under = re.search(rf"{amount_pattern}\s*(?:तक|से कम|पर्यंत)", text)
            if local_under:
                value = _voice_amount_to_lakh(local_under.group(1), local_under.group(2))
                if value is not None:
                    parsed["max_budget"] = int(value)
        if over_match:
            value = _voice_amount_to_lakh(over_match.group(1), over_match.group(2))
            if value is not None:
                parsed["min_budget"] = int(value)
        if budget_match and "max_budget" not in parsed:
            value = _voice_amount_to_lakh(budget_match.group(1), budget_match.group(2))
            if value is not None:
                parsed["max_budget"] = int(value)

    # Known aliases correct speech-to-text spelling variants; this is not a city whitelist.
    aliases = {
        "alibaug": "Alibaug", "alibag": "Alibaug",
        "अलीबाग": "Alibaug", "अलिबाग": "Alibaug",
        "karjat": "Karjat", "कर्जत": "Karjat",
        "khopoli": "Khopoli", "खोपोली": "Khopoli",
        "lonavala": "Lonavala", "लोणावळा": "Lonavala",
        "navi mumbai": "Navi Mumbai", "navimumbai": "Navi Mumbai",
        "मुंबई": "Mumbai", "mumbai": "Mumbai", "bombay": "Mumbai",
        "ठाणे": "Thane", "thane": "Thane",
        "पुणे": "Pune", "pune": "Pune",
        "पनवेल": "Panvel", "panvel": "Panvel",
        "नवी मुंबई": "Navi Mumbai",
        "वाशी": "Vashi", "vashi": "Vashi",
    }

    # Remove conversational/search words around a location, in English, Hindi and Marathi.
    leading_noise = re.compile(
        r"^(?:(?:please|hey|okay|ok|show me|show|find|search for|search|"
        r"look for|i want|i need|give me|can you show|properties in|property in|"
        r"मुझे|मुझको|मला|मला पाहिजे|मला हवे आहे|दाखवा|दाखव|शोधा|शोधून द्या)\s*)+",
        re.IGNORECASE,
    )
    trailing_noise = re.compile(
        r"(?:\s+(?:properties|property|homes|home|houses|house|flats|flat|"
        r"apartments|apartment|for sale|for rent|to rent|rent|sale|buy|purchase|"
        r"please|दिखाओ|दिखाइए|बताओ|खोजो|दाखवा|दाखव|शोधा|घर|प्रॉपर्टी|मालमत्ता))+$",
        re.IGNORECASE,
    )

    city = None

    # English-style location phrase: "properties in Karjat", "near Alibaug".
    location_match = re.search(
        r"\b(?:in|at|near|around|within)\s+(.+?)(?=\s+(?:under|below|less than|between|above|over|more than|minimum|maximum|budget|around|approximately|with|for sale|for rent|to rent|rent|sale|buy|purchase|and)\b|$)",
        text,
    )
    if location_match:
        city = location_match.group(1).strip(" .,!?:;")
        city = re.sub(r"^(?:the city of|city of)\s+", "", city)

    # Hindi/Marathi postpositions: "Alibaug mein", "अलीबाग में", "Karjat madhye".
    if not city:
        local_match = re.search(
            r"(.{2,90}?)\s*(?:में|मे|मध्ये|जवळ|mein|me|madhye|javal)(?:\s|$)",
            text,
        )
        if local_match:
            city = local_match.group(1).strip(" .,!?:;")

    if city:
        city = leading_noise.sub("", city).strip()
        city = trailing_noise.sub("", city).strip(" .,!?:;")

    # Bare location or noun-first command: "Alibaug", "Karjat property", "show homes Khopoli".
    if not city:
        candidate = leading_noise.sub("", text).strip()
        candidate = re.sub(
            r"^(?:properties|property|homes|home|houses|house|flats|flat|apartments|apartment)\s+",
            "", candidate, flags=re.IGNORECASE,
        )
        candidate = trailing_noise.sub("", candidate).strip(" .,!?:;")
        # If a phrase has a known location anywhere, prefer that location token/phrase.
        for spoken_name in sorted(aliases, key=len, reverse=True):
            if spoken_name in candidate:
                candidate = spoken_name
                break
        generic_only = {
            "show", "search", "find", "property", "properties", "home", "homes",
            "house", "houses", "flat", "flats", "apartment", "apartments",
            "for", "sale", "rent", "buy", "purchase", "दिखाओ", "दिखाइए",
            "दाखवा", "शोधा", "घर", "प्रॉपर्टी", "मालमत्ता",
        }
        if candidate and candidate not in generic_only and len(candidate) <= 90:
            city = candidate

    if city:
        city = leading_noise.sub("", city).strip()
        city = trailing_noise.sub("", city).strip(" .,!?:;")
        city = re.sub(r"\s+(?:में|मे|मध्ये|जवळ|mein|me|madhye|javal)$", "", city, flags=re.IGNORECASE)
        if city:
            city = aliases.get(city.casefold(), city)
            city = normalize_squareyards_location(city)
            if city.isascii():
                city = " ".join(part.capitalize() for part in city.split())
            if len(city) <= 90:
                parsed["city"] = city

    return parsed


VOICE_PACK_DEFAULT_GENDER = {
    "bollywood": "male",
    "comedy": "female",
    "cricket": "male",
    "luxury_agent": "female",
    "royal_judge": "male",
}

# Five different standard Indian neural voice identities where the locale offers them.
# Marathi currently uses its available Aarohi/Manohar pair with distinct pack prosody.
VOICE_PACK_VOICE_IDS = {
    "en-IN": {
        "bollywood": {"male": "en-IN-PrabhatNeural", "female": "en-IN-AartiNeural"},
        "comedy": {"male": "en-IN-AaravNeural", "female": "en-IN-KavyaNeural"},
        "cricket": {"male": "en-IN-KunalNeural", "female": "en-IN-AashiNeural"},
        "luxury_agent": {"male": "en-IN-ArjunNeural", "female": "en-IN-NeerjaNeural"},
        "royal_judge": {"male": "en-IN-RehaanNeural", "female": "en-IN-AnanyaNeural"},
    },
    "hi-IN": {
        "bollywood": {"male": "hi-IN-MadhurNeural", "female": "hi-IN-SwaraNeural"},
        "comedy": {"male": "hi-IN-AaravNeural", "female": "hi-IN-KavyaNeural"},
        "cricket": {"male": "hi-IN-KunalNeural", "female": "hi-IN-SwaraNeural"},
        "luxury_agent": {"male": "hi-IN-AaravNeural", "female": "hi-IN-AnanyaNeural"},
        "royal_judge": {"male": "hi-IN-RehaanNeural", "female": "hi-IN-KavyaNeural"},
    },
    "mr-IN": {
        "bollywood": {"male": "mr-IN-ManoharNeural", "female": "mr-IN-AarohiNeural"},
        "comedy": {"male": "mr-IN-ManoharNeural", "female": "mr-IN-AarohiNeural"},
        "cricket": {"male": "mr-IN-ManoharNeural", "female": "mr-IN-AarohiNeural"},
        "luxury_agent": {"male": "mr-IN-ManoharNeural", "female": "mr-IN-AarohiNeural"},
        "royal_judge": {"male": "mr-IN-ManoharNeural", "female": "mr-IN-AarohiNeural"},
    },
}


def _resolve_voice_pack(language="en-IN", requested_gender="auto", personality="luxury_agent"):
    """Resolve a pack-specific neural voice identity and its actual gender."""
    language = str(language or "en-IN")
    personality = str(personality or "luxury_agent")
    requested_gender = str(requested_gender or "auto").lower()
    actual_gender = (
        VOICE_PACK_DEFAULT_GENDER.get(personality, "female")
        if requested_gender == "auto" else requested_gender
    )
    if actual_gender not in ("male", "female"):
        actual_gender = VOICE_PACK_DEFAULT_GENDER.get(personality, "female")
    language_packs = VOICE_PACK_VOICE_IDS.get(language, VOICE_PACK_VOICE_IDS["en-IN"])
    pack_voices = language_packs.get(personality, language_packs["luxury_agent"])
    return pack_voices.get(actual_gender, pack_voices["female"]), actual_gender


@st.cache_data(ttl=86400, max_entries=40, show_spinner=False)
def _make_natural_voice_audio(text, voice_name, personality="luxury_agent"):
    """Generate a complete neural MP3 with retries and a locale-safe voice fallback."""
    import edge_tts

    requested_voice = str(voice_name or "en-IN-NeerjaNeural")
    locale = requested_voice.split("-")[0].lower()
    voice_lower = requested_voice.lower()
    requested_is_male = any(token in voice_lower for token in (
        "aarav", "arjun", "kunal", "rehaan", "prabhat", "madhur", "manohar"
    ))

    # Use only standard Microsoft neural voice IDs documented for each locale.
    voice_fallbacks = {
        "en": ("en-IN-PrabhatNeural", "en-IN-AaravNeural", "en-IN-NeerjaNeural", "en-IN-AartiNeural"),
        "hi": ("hi-IN-MadhurNeural", "hi-IN-AaravNeural", "hi-IN-SwaraNeural", "hi-IN-AnanyaNeural"),
        "mr": ("mr-IN-ManoharNeural", "mr-IN-AarohiNeural"),
    }
    candidates = [requested_voice]
    # Keep fallback gender consistent whenever the locale offers both genders.
    if locale == "en":
        preferred = ("en-IN-PrabhatNeural", "en-IN-AaravNeural") if requested_is_male else ("en-IN-NeerjaNeural", "en-IN-AartiNeural")
    elif locale == "hi":
        preferred = ("hi-IN-MadhurNeural", "hi-IN-AaravNeural") if requested_is_male else ("hi-IN-SwaraNeural", "hi-IN-AnanyaNeural")
    elif locale == "mr":
        preferred = ("mr-IN-ManoharNeural",) if requested_is_male else ("mr-IN-AarohiNeural",)
    else:
        preferred = voice_fallbacks["en"]
    candidates = list(dict.fromkeys(candidates + list(preferred) + list(voice_fallbacks.get(locale, voice_fallbacks["en"]))))

    # Moderate delivery differences: clear and natural, not artificially slow.
    style_settings = {
        "bollywood": ("-8%", "+5Hz"),
        "comedy": ("+8%", "+5Hz"),
        "cricket": ("+12%", "+4Hz"),
        "luxury_agent": ("+0%", "+0Hz"),
        "royal_judge": ("-10%", "-3Hz"),
    }
    rate, pitch = style_settings.get(str(personality), style_settings["luxury_agent"])

    async def _render_with_voice(candidate_voice):
        communicate = edge_tts.Communicate(
            text=str(text),
            voice=candidate_voice,
            rate=rate,
            volume="+0%",
            pitch=pitch,
        )
        audio_parts = []
        async for chunk in communicate.stream():
            if chunk.get("type") == "audio" and chunk.get("data"):
                audio_parts.append(chunk["data"])
        audio = b"".join(audio_parts)
        if not audio:
            raise RuntimeError("The speech service returned an empty audio response.")
        return audio

    async def _render():
        errors = []
        for candidate_voice in candidates:
            # Edge's websocket can close before turn.start; retry transient failures.
            for attempt in range(3):
                try:
                    return await asyncio.wait_for(
                        _render_with_voice(candidate_voice), timeout=60
                    )
                except Exception as exc:
                    errors.append(f"{candidate_voice}: {type(exc).__name__}: {exc}")
                    if attempt < 2:
                        await asyncio.sleep(0.8 * (attempt + 1))
        detail = " | ".join(errors[-3:])
        raise RuntimeError(
            "Could not generate speech after retries and voice fallback. " + detail[:500]
        )

    return asyncio.run(_render())


def _play_voice_audio(audio_bytes, spoken_text, language="en-IN",
                      gender="female", personality="luxury_agent"):
    """Autoplay a neural MP3 and expose a stop control in the same player frame."""
    import base64
    audio_b64 = base64.b64encode(audio_bytes).decode("ascii")
    safe_text = json.dumps(str(spoken_text or ""), ensure_ascii=False)
    safe_language = json.dumps(str(language or "en-IN"))
    safe_gender = json.dumps(str(gender or "female"))
    safe_personality = json.dumps(str(personality or "luxury_agent"))
    st.components.v1.html(
        f"""
        <div style="display:flex;align-items:center;gap:10px;padding:4px 0;
                    font-family:Inter,Arial,sans-serif;">
          <button id="smartproperty-stop-voice" type="button"
            style="border:1px solid #e7b5b5;border-radius:10px;padding:8px 14px;
                   background:#fff1f1;color:#9d2424;font-weight:750;cursor:pointer;">
            ■ Stop Voice
          </button>
          <span id="smartproperty-voice-status"
            style="font-size:12px;color:#64748b;">Voice narration playing…</span>
        </div>
        <audio id="smartproperty-auto-voice" autoplay playsinline
               style="display:none"
               src="data:audio/mp3;base64,{audio_b64}"></audio>
        <script>
        (() => {{
          const audio = document.getElementById("smartproperty-auto-voice");
          const stop = document.getElementById("smartproperty-stop-voice");
          const status = document.getElementById("smartproperty-voice-status");
          const text = {safe_text};
          const lang = {safe_language};
          const gender = {safe_gender};
          const style = {safe_personality};
          let stopped = false;
          let fallbackStarted = false;
          const stopPlayback = () => {{
            stopped = true;
            try {{ audio.pause(); audio.currentTime = 0; }} catch(e) {{}}
            if ("speechSynthesis" in window) window.speechSynthesis.cancel();
            status.textContent = "Voice stopped.";
            stop.disabled = true;
            stop.textContent = "✓ Voice Stopped";
          }};
          stop.addEventListener("click", stopPlayback);
          audio.addEventListener("ended", () => {{
            if (!stopped) status.textContent = "Voice narration finished.";
            stop.disabled = true;
            stop.textContent = "✓ Finished";
          }});
          const speakFallback = () => {{
            if (stopped || fallbackStarted || !("speechSynthesis" in window) || !text) return;
            fallbackStarted = true;
            window.speechSynthesis.cancel();
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = lang;
            const presets = {{
              bollywood: [0.92, 0.98],
              comedy: [1.08, 1.08],
              cricket: [1.12, 1.04],
              luxury_agent: [1.00, 1.00],
              royal_judge: [0.90, 0.94]
            }};
            const preset = presets[style] || presets.luxury_agent;
            utterance.rate = preset[0];
            utterance.pitch = preset[1];
            const voices = window.speechSynthesis.getVoices();
            const langPrefix = lang.split("-")[0].toLowerCase();
            const matching = voices.filter(v =>
              (v.lang || "").toLowerCase().startsWith(langPrefix)
            );
            const genderWords = gender === "male"
              ? ["male", "man", "prabhat", "madhur", "manohar"]
              : ["female", "woman", "neerja", "swara", "aarohi"];
            const preferred = matching.find(v =>
              genderWords.some(word => v.name.toLowerCase().includes(word))
            );
            if (preferred) utterance.voice = preferred;
            window.speechSynthesis.speak(utterance);
          }};
          audio.play().catch(() => speakFallback());
          audio.addEventListener("error", speakFallback, {{ once: true }});
        }})();
        </script>
        """,
        height=54,
    )




# ============================================================
# MULTILINGUAL DYNAMIC VOICE DIALOGUES
# Five packs x three languages. Each situation has four lines.
# Dialogue rotation is per session and avoids immediate repeats.
# ============================================================
VOICE_DIALOGUES = {
    "bollywood": {
        "en-IN": {
            "search": [
                "Lights, camera, house hunt! {location} is our next big scene. Budget: {budget}.",
                "The story moves to {location}! Let's find a property worthy of the big screen.",
                "A new address, a new blockbuster. Searching {location} with your budget of {budget}.",
                "Plot twist incoming! Your next dream home could be waiting in {location}.",
            ],
            "found": [
                "What an entry! {count} properties found in {location}. The spotlight is yours!",
                "A blockbuster result! {count} options in {location}. One of these could steal the show.",
                "Interval is over and the property hunt is alive! {count} matches in {location}.",
                "The camera loves this location! {count} properties found. Your next scene starts here.",
            ],
            "empty": [
                "That plot twist was not in the script. No exact matches in {location}. Let's change the filters, not the city.",
                "No properties made the final cut in {location}. Try a wider budget or fewer filters.",
                "The casting call is open, but no listing showed up in {location}. Let's try again.",
                "No exact-location stars found in {location}. We won't fake a nearby-city cameo. Try another filter.",
            ],
        },
        "hi-IN": {
            "search": [
                "लाइट्स, कैमरा, घर की तलाश! अगला सीन {location} में है। आपका बजट है {budget}।",
                "कहानी अब {location} पहुँची है! चलिए, आपके सपनों वाला घर ढूँढते हैं।",
                "नया पता, नई ब्लॉकबस्टर! {location} में {budget} के हिसाब से प्रॉपर्टी खोज रहे हैं।",
                "कहानी में ट्विस्ट आ सकता है! शायद आपका अगला घर {location} में इंतज़ार कर रहा है।",
            ],
            "found": [
                "क्या शानदार एंट्री है! {location} में {count} प्रॉपर्टी मिलीं। अब स्पॉटलाइट आपकी!",
                "ब्लॉकबस्टर नतीजे! {location} में {count} विकल्प मिले हैं। इनमें से कोई दिल जीत सकता है।",
                "इंटरवल खत्म, घर की तलाश जारी! {location} में {count} विकल्प मिले हैं।",
                "कैमरा भी इस लोकेशन को पसंद कर रहा है! {location} में {count} प्रॉपर्टी मिलीं।",
            ],
            "empty": [
                "अरे, कहानी में ये ट्विस्ट नहीं था! {location} में सटीक प्रॉपर्टी नहीं मिली। शहर नहीं, पहले फ़िल्टर बदलकर देखते हैं।",
                "{location} में कोई प्रॉपर्टी फाइनल नहीं हुई। बजट थोड़ा बढ़ाएँ या फ़िल्टर कम करें।",
                "ऑडिशन जारी है, लेकिन {location} में अभी कोई लिस्टिंग नहीं मिली। एक और कोशिश करें?",
                "{location} में सटीक लोकेशन वाली प्रॉपर्टी नहीं मिली। हम पास के शहर को आपका शहर बताकर नहीं दिखाएँगे।",
            ],
        },
        "mr-IN": {
            "search": [
                "लाईट्स, कॅमेरा, घराचा शोध! पुढचं दृश्य {location} मध्ये. तुमचं बजेट {budget}.",
                "कथा आता {location} मध्ये पोहोचली आहे! चला, स्वप्नातलं घर शोधूया.",
                "नवा पत्ता, नवी ब्लॉकबस्टर! {location} मध्ये {budget} पर्यंत प्रॉपर्टी शोधत आहोत.",
                "कथेत ट्विस्ट येऊ शकतो! तुमचं पुढचं घर कदाचित {location} मध्ये वाट पाहत असेल.",
            ],
            "found": [
                "काय भारी एन्ट्री! {location} मध्ये {count} प्रॉपर्टीज मिळाल्या. आता स्पॉटलाइट तुमच्यावर!",
                "ब्लॉकबस्टर निकाल! {location} मध्ये {count} पर्याय मिळाले. एखादा पर्याय मन जिंकू शकतो.",
                "इंटरव्हल संपला, घराचा शोध सुरूच! {location} मध्ये {count} पर्याय मिळाले.",
                "कॅमेरालाही ही लोकेशन आवडली! {location} मध्ये {count} प्रॉपर्टीज मिळाल्या.",
            ],
            "empty": [
                "अरेरे, कथेत असा ट्विस्ट नव्हता! {location} मध्ये अचूक प्रॉपर्टी मिळाली नाही. आधी फिल्टर्स बदलून पाहूया.",
                "{location} मधली कोणतीही प्रॉपर्टी फायनल झाली नाही. बजेट वाढवा किंवा फिल्टर्स कमी करा.",
                "ऑडिशन सुरू आहे, पण {location} मध्ये लिस्टिंग मिळाली नाही. पुन्हा प्रयत्न करूया.",
                "{location} मध्ये अचूक लोकेशनची प्रॉपर्टी नाही. जवळचं शहर तुमचं शहर म्हणून दाखवणार नाही.",
            ],
        },
    },
    "comedy": {
        "en-IN": {
            "search": [
                "Searching {location} with {budget}. Wallet, please don't faint.",
                "Let's find a home in {location}. Your bank account has been warned.",
                "House hunt in {location}! Dreams are unlimited; the budget has other plans.",
                "Checking {location} for your next home. EMI jokes are loading.",
            ],
            "found": [
                "Good news! {count} homes in {location}. Your wallet may now begin negotiating.",
                "{count} options found in {location}! Your bank balance has left the chat.",
                "Look at that! {count} properties in {location}. Don't celebrate until the EMI agrees.",
                "We found {count} matches in {location}. Your future sofa is already judging your choices.",
            ],
            "empty": [
                "No exact matches in {location}. Even the listings are playing hard to get. Try relaxing the filters.",
                "Nothing found in {location}. Your wallet can stop sweating for now. Try another budget.",
                "Zero matches! The property market is ghosting us. Let's widen the search filters.",
                "No exact listings in {location}. We won't send you on a blind date with a nearby city.",
            ],
        },
        "hi-IN": {
            "search": [
                "{location} में {budget} के बजट में घर ढूँढ रहे हैं। वॉलेट भाई, बेहोश मत होना!",
                "{location} में घर खोजते हैं। बैंक अकाउंट को पहले ही चेतावनी दे दी है।",
                "घर के सपने बड़े हैं, बजट थोड़ा शर्मीला है! चलिए {location} देखते हैं।",
                "{location} में आपका अगला घर खोज रहे हैं। EMI वाले चुटकुले रास्ते में हैं!",
            ],
            "found": [
                "खुशखबरी! {location} में {count} घर मिले। अब वॉलेट से बातचीत शुरू करें!",
                "{location} में {count} विकल्प मिले! बैंक बैलेंस अभी चैट छोड़कर चला गया है।",
                "वाह! {location} में {count} प्रॉपर्टी मिलीं। EMI की मंज़ूरी के बाद ही पार्टी करना!",
                "{location} में {count} विकल्प मिले। आपका भविष्य वाला सोफा भी आपकी पसंद जज कर रहा है!",
            ],
            "empty": [
                "{location} में सटीक विकल्प नहीं मिले। लगता है प्रॉपर्टी भी नखरे दिखा रही है! फ़िल्टर थोड़ा कम करें।",
                "कुछ नहीं मिला! फिलहाल आपका वॉलेट चैन की साँस ले सकता है। बजट बदलकर देखें।",
                "ज़ीरो मैच! लगता है मार्केट हमें भाव नहीं दे रहा। फ़िल्टर थोड़ा ढीला करें।",
                "{location} में लिस्टिंग नहीं मिली। किसी दूसरे शहर को चुपके से आपका शहर बनाकर नहीं दिखाएँगे!",
            ],
        },
        "mr-IN": {
            "search": [
                "{location} मध्ये {budget} बजेटमध्ये घर शोधतोय. वॉलेटभाऊ, बेशुद्ध होऊ नकोस!",
                "{location} मध्ये घर शोधूया. बँक खात्याला आधीच सावध केलंय.",
                "स्वप्नं मोठी आहेत, बजेट थोडं लाजतंय! चला {location} पाहूया.",
                "{location} मध्ये तुमचं पुढचं घर शोधतोय. EMI चे विनोद तयार आहेत!",
            ],
            "found": [
                "गुड न्यूज! {location} मध्ये {count} घरं मिळाली. आता वॉलेटशी चर्चा करा!",
                "{location} मध्ये {count} पर्याय मिळाले! बँक बॅलन्सने तर चॅट सोडली आहे.",
                "वा! {location} मध्ये {count} प्रॉपर्टीज मिळाल्या. EMI हो म्हणेपर्यंत पार्टी नको!",
                "{location} मध्ये {count} पर्याय मिळाले. तुमचा होणारा सोफा पण तुमची निवड तपासत आहे!",
            ],
            "empty": [
                "{location} मध्ये अचूक पर्याय मिळाले नाहीत. प्रॉपर्टीही भाव खातायत बहुतेक! फिल्टर्स कमी करा.",
                "काहीच मिळालं नाही! निदान वॉलेटला थोडा आराम. बजेट बदलून पाहा.",
                "झिरो मॅच! मार्केट आपल्याला भाव देत नाहीये. फिल्टर्स थोडे सैल करूया.",
                "{location} मध्ये लिस्टिंग नाही. जवळचं शहर तुमचं शहर असल्यासारखं दाखवणार नाही!",
            ],
        },
    },
    "cricket": {
        "en-IN": {
            "search": [
                "And we're live in {location}! Target budget: {budget}. Let's play for the dream home.",
                "The search is underway in {location}. Budget is set; let's see who makes the team.",
                "A fresh innings begins in {location}. Time to find a property that hits the boundary.",
                "Bowler ready, search ready! Looking for your next home in {location}.",
            ],
            "found": [
                "What a shot! {count} properties found in {location}. That's straight to the boundary!",
                "The scoreboard says {count} options in {location}. Pick your player of the match.",
                "A solid innings! {count} property matches in {location}. The choice is yours.",
                "That's a clean hit! {count} listings in {location}. No need for a third umpire yet.",
            ],
            "empty": [
                "No exact-location score in {location}. The innings isn't over; try changing the filters.",
                "That's a dot ball: no exact matches in {location}. Let's adjust the field and try again.",
                "The scoreboard is still zero for {location}. Widen the budget or remove a filter.",
                "No listings in {location}. We won't count a nearby city as a boundary. Try another filter.",
            ],
        },
        "hi-IN": {
            "search": [
                "{location} के मैदान में मैच शुरू! बजट है {budget}। चलिए, ड्रीम होम के लिए खेलते हैं।",
                "{location} में सर्च शुरू हो गई है। देखते हैं कौन-सी प्रॉपर्टी टीम में आती है!",
                "{location} में नई पारी शुरू! ऐसी प्रॉपर्टी ढूँढेंगे जो सीधा बाउंड्री मारे।",
                "गेंदबाज़ तैयार, सर्च तैयार! {location} में आपका अगला घर खोज रहे हैं।",
            ],
            "found": [
                "क्या शॉट है! {location} में {count} प्रॉपर्टी मिलीं। सीधा बाउंड्री के पार!",
                "स्कोरबोर्ड पर {location} के {count} विकल्प हैं। अब अपना मैन ऑफ द मैच चुनिए!",
                "शानदार पारी! {location} में {count} प्रॉपर्टी मैच हुईं। फैसला आपका है।",
                "सीधा छक्का! {location} में {count} लिस्टिंग मिलीं। अभी थर्ड अंपायर की ज़रूरत नहीं!",
            ],
            "empty": [
                "{location} में सटीक लोकेशन का स्कोर नहीं बना। मैच बाकी है, फ़िल्टर बदलकर देखें।",
                "ये हुई डॉट बॉल! {location} में सटीक विकल्प नहीं मिले। फिर से कोशिश करते हैं।",
                "{location} का स्कोरबोर्ड अभी शून्य है। बजट बढ़ाएँ या कोई फ़िल्टर हटाएँ।",
                "{location} में लिस्टिंग नहीं मिली। पास के शहर को बाउंड्री बताकर नहीं गिनेंगे!",
            ],
        },
        "mr-IN": {
            "search": [
                "{location} च्या मैदानात सामना सुरू! बजेट आहे {budget}. चला, ड्रीम होमसाठी खेळूया.",
                "{location} मध्ये शोध सुरू झाला आहे. कोणती प्रॉपर्टी टीममध्ये येते ते पाहूया!",
                "{location} मध्ये नवी इनिंग सुरू! बाउंड्री मारणारी प्रॉपर्टी शोधूया.",
                "गोलंदाज तयार, सर्च तयार! {location} मध्ये तुमचं पुढचं घर शोधतोय.",
            ],
            "found": [
                "काय फटका आहे! {location} मध्ये {count} प्रॉपर्टीज मिळाल्या. थेट बाउंड्री पार!",
                "स्कोअरबोर्डवर {location} चे {count} पर्याय आहेत. आता मॅन ऑफ द मॅच निवडा!",
                "छान खेळी! {location} मध्ये {count} प्रॉपर्टीज जुळल्या. निर्णय तुमचा!",
                "थेट षटकार! {location} मध्ये {count} लिस्टिंग मिळाली. अजून थर्ड अंपायर नको!",
            ],
            "empty": [
                "{location} मध्ये अचूक लोकेशनचा स्कोअर झाला नाही. सामना बाकी आहे, फिल्टर्स बदला.",
                "ही झाली डॉट बॉल! {location} मध्ये अचूक पर्याय नाहीत. पुन्हा प्रयत्न करूया.",
                "{location} चा स्कोअरबोर्ड अजून शून्य आहे. बजेट वाढवा किंवा फिल्टर काढा.",
                "{location} मध्ये लिस्टिंग नाही. जवळच्या शहराला बाउंड्री म्हणून मोजणार नाही!",
            ],
        },
    },
    "luxury_agent": {
        "en-IN": {
            "search": [
                "A refined search begins in {location}, curated around your budget of {budget}.",
                "Let's explore distinguished addresses in {location}, with your preferences in focus.",
                "Your next address deserves careful selection. Searching {location} now.",
                "Discovering considered property options in {location}. Quality first, always.",
            ],
            "found": [
                "A considered selection: {count} property options are available in {location}.",
                "Your shortlist is ready. We found {count} matching properties in {location}.",
                "An excellent start. {count} options in {location} are ready for your review.",
                "Your next address may be among these {count} options in {location}.",
            ],
            "empty": [
                "No exact matches are available in {location} for these filters. We can refine your preferences.",
                "This search returned no exact listings in {location}. Consider adjusting the budget or property filters.",
                "A precise match has not appeared in {location} yet. Let us broaden the criteria thoughtfully.",
                "No verified exact-location options were returned for {location}. We will not substitute another city.",
            ],
        },
        "hi-IN": {
            "search": [
                "{location} में आपकी {budget} की पसंद के अनुसार एक प्रीमियम प्रॉपर्टी खोज शुरू करते हैं।",
                "चलिए, {location} में आपके लिए चुनिंदा और बेहतरीन पते तलाशते हैं।",
                "आपका अगला पता खास होना चाहिए। {location} में खोज शुरू है।",
                "{location} में आपकी पसंद के अनुसार प्रॉपर्टी विकल्प खोजे जा रहे हैं।",
            ],
            "found": [
                "आपके लिए चुनिंदा विकल्प तैयार हैं। {location} में {count} प्रॉपर्टी मिलीं।",
                "आपकी शॉर्टलिस्ट तैयार है। {location} में {count} मिलते-जुलते विकल्प मिले हैं।",
                "शानदार शुरुआत। {location} में {count} विकल्प आपकी समीक्षा के लिए तैयार हैं।",
                "आपका अगला खास पता शायद {location} के इन {count} विकल्पों में हो।",
            ],
            "empty": [
                "इन फ़िल्टर के साथ {location} में सटीक विकल्प नहीं मिले। आपकी पसंद के अनुसार फ़िल्टर बदल सकते हैं।",
                "{location} में सटीक लिस्टिंग नहीं मिली। बजट या प्रॉपर्टी फ़िल्टर बदलकर देखें।",
                "{location} में अभी सही विकल्प नहीं मिला। चलिए, खोज के मापदंड थोड़ा बढ़ाते हैं।",
                "{location} में सटीक लोकेशन के विकल्प नहीं मिले। हम किसी दूसरे शहर को विकल्प बनाकर नहीं दिखाएँगे।",
            ],
        },
        "mr-IN": {
            "search": [
                "{location} मध्ये तुमच्या {budget} बजेटनुसार प्रीमियम प्रॉपर्टीचा शोध सुरू करूया.",
                "चला, {location} मधील तुमच्यासाठी निवडक आणि उत्तम पत्ते पाहूया.",
                "तुमचा पुढचा पत्ता खास असायला हवा. {location} मध्ये शोध सुरू आहे.",
                "{location} मध्ये तुमच्या पसंतीनुसार प्रॉपर्टी पर्याय शोधत आहोत.",
            ],
            "found": [
                "तुमच्यासाठी निवडक पर्याय तयार आहेत. {location} मध्ये {count} प्रॉपर्टीज मिळाल्या.",
                "तुमची शॉर्टलिस्ट तयार आहे. {location} मध्ये {count} जुळणारे पर्याय मिळाले.",
                "उत्तम सुरुवात. {location} मधील {count} पर्याय पाहण्यासाठी तयार आहेत.",
                "तुमचा पुढचा खास पत्ता कदाचित {location} मधील या {count} पर्यायांमध्ये असेल.",
            ],
            "empty": [
                "या फिल्टर्सनुसार {location} मध्ये अचूक पर्याय मिळाले नाहीत. तुमच्या पसंतीनुसार फिल्टर्स बदलूया.",
                "{location} मध्ये अचूक लिस्टिंग मिळाली नाही. बजेट किंवा प्रॉपर्टी फिल्टर्स बदला.",
                "{location} मध्ये अजून योग्य पर्याय मिळाला नाही. शोधाचे निकष थोडे वाढवूया.",
                "{location} मध्ये अचूक लोकेशनचे पर्याय नाहीत. दुसरे शहर तुमच्या शोधात मिसळणार नाही.",
            ],
        },
    },
    "royal_judge": {
        "en-IN": {
            "search": [
                "Order in the property court! We shall examine {location} within {budget}.",
                "The court is now in session. Searching {location}; the budget shall be respected.",
                "Your Honour, the next case is {location}. Let the property evidence arrive.",
                "The bench has approved this search. Find a worthy address in {location}.",
            ],
            "found": [
                "The court has reviewed the evidence: {count} properties found in {location}. Shortlist approved.",
                "Order! {count} options in {location} meet the search. The final verdict is yours.",
                "The property court records {count} matches in {location}. Proceed to inspect the evidence.",
                "Verdict: {count} options found in {location}. Choose wisely; the court is watching.",
            ],
            "empty": [
                "The court finds no exact matches in {location}. No nearby-city substitutions shall be permitted.",
                "No listing has satisfied the court in {location}. Amend the filters and submit again.",
                "The evidence is insufficient: zero exact matches in {location}. The case remains open.",
                "Order! No exact property in {location}. The court recommends revising the budget or filters.",
            ],
        },
        "hi-IN": {
            "search": [
                "प्रॉपर्टी अदालत में खामोशी! {location} में {budget} के अंदर तलाश शुरू की जाती है।",
                "अदालत की कार्यवाही शुरू! {location} की खोज होगी और बजट का सम्मान किया जाएगा।",
                "माननीय अदालत, अगला मामला {location} का है। प्रॉपर्टी के सबूत पेश किए जाएँ!",
                "पीठ ने इस खोज को मंज़ूरी दी है। {location} में एक योग्य पता तलाशिए।",
            ],
            "found": [
                "अदालत ने सबूत देख लिए हैं: {location} में {count} प्रॉपर्टी मिलीं। शॉर्टलिस्ट मंज़ूर!",
                "खामोश! {location} में {count} विकल्प मिले हैं। अंतिम फैसला अब आपका है।",
                "प्रॉपर्टी अदालत में {location} के {count} विकल्प दर्ज किए जाते हैं। जाँच शुरू करें।",
                "फैसला: {location} में {count} विकल्प मिले। सोच-समझकर चुनिए, अदालत की नज़र है!",
            ],
            "empty": [
                "अदालत को {location} में सटीक विकल्प नहीं मिले। पास के शहर की प्रॉपर्टी दिखाने की अनुमति नहीं है।",
                "{location} में कोई लिस्टिंग अदालत को संतुष्ट नहीं कर पाई। फ़िल्टर बदलकर दोबारा पेश हों।",
                "सबूत कम हैं: {location} में सटीक विकल्प शून्य। मामला अभी खुला है।",
                "अदालत का आदेश! {location} में सटीक प्रॉपर्टी नहीं मिली। बजट या फ़िल्टर में संशोधन करें।",
            ],
        },
        "mr-IN": {
            "search": [
                "प्रॉपर्टी दरबारात शांतता! {location} मध्ये {budget} च्या आत शोध सुरू करीत आहोत.",
                "दरबाराची सुनावणी सुरू! {location} चा शोध घेऊ आणि बजेटचा मान राखू.",
                "माननीय न्यायालय, पुढील प्रकरण {location} चे आहे. प्रॉपर्टीचे पुरावे सादर करा!",
                "न्यायपीठाने या शोधाला मंजुरी दिली आहे. {location} मध्ये योग्य पत्ता शोधा.",
            ],
            "found": [
                "न्यायालयाने पुरावे तपासले: {location} मध्ये {count} प्रॉपर्टीज मिळाल्या. शॉर्टलिस्ट मंजूर!",
                "शांतता! {location} मध्ये {count} पर्याय मिळाले. अंतिम निर्णय आता तुमचा.",
                "प्रॉपर्टी दरबारात {location} चे {count} पर्याय नोंदवले आहेत. तपासणी सुरू करा.",
                "निकाल: {location} मध्ये {count} पर्याय मिळाले. विचारपूर्वक निवडा, दरबार लक्ष ठेवून आहे!",
            ],
            "empty": [
                "{location} मध्ये अचूक पर्याय मिळाले नाहीत. जवळच्या शहरातील प्रॉपर्टी दाखवण्याची परवानगी नाही.",
                "{location} मधील कोणतीही लिस्टिंग न्यायालयाला मान्य झाली नाही. फिल्टर्स बदलून पुन्हा या.",
                "पुरावे अपुरे आहेत: {location} मध्ये अचूक पर्याय शून्य. प्रकरण अजून सुरू आहे.",
                "न्यायालयाचा आदेश! {location} मध्ये अचूक प्रॉपर्टी नाही. बजेट किंवा फिल्टर्स बदला.",
            ],
        },
    },
}

def _dynamic_voice_dialogue(personality, language, situation, **values):
    """Choose a varied, localized dialogue for the active voice pack."""
    pack = str(personality or "luxury_agent")
    lang = str(language or "en-IN")
    if pack not in VOICE_DIALOGUES:
        pack = "luxury_agent"
    if lang not in ("en-IN", "hi-IN", "mr-IN"):
        lang = "en-IN"
    situation = situation if situation in ("search", "found", "empty") else "found"
    templates = VOICE_DIALOGUES[pack][lang][situation]
    key = f"_voice_dialogue_last_{pack}_{lang}_{situation}"
    previous = st.session_state.get(key)
    choices = [i for i in range(len(templates)) if i != previous]
    # Stable round-robin-like rotation; no random dependency or immediate repeats.
    counter_key = key + "_counter"
    counter = int(st.session_state.get(counter_key, 0))
    index = choices[counter % len(choices)] if choices else 0
    st.session_state[counter_key] = counter + 1
    st.session_state[key] = index
    defaults = {
        "location": "your selected area",
        "budget": "your selected budget",
        "count": 0,
    }
    defaults.update(values)
    try:
        return templates[index].format(**defaults)
    except Exception:
        return templates[index].format(location=defaults["location"], budget=defaults["budget"], count=defaults["count"])


def _voice_personality_text(text, personality, language="en-IN"):
    """Add a light, original character flavour without impersonating a real person."""
    text = str(text or "").strip()
    style = str(personality or "luxury_agent")
    openers = {
        "bollywood": {
            "en-IN": "Ladies and gentlemen, the property hunt begins! ",
            "hi-IN": "देवियों और सज्जनों, प्रॉपर्टी की शानदार तलाश शुरू होती है! ",
            "mr-IN": "मंडळी, आपल्या घराच्या शोधाची शानदार सुरुवात करूया! ",
        },
        "comedy": {
            "en-IN": "Okay boss, house-hunting mode: ON. Wallet, stay calm! ",
            "hi-IN": "अरे बॉस, घर ढूँढते हैं! बजट को हार्ट अटैक नहीं देना है! ",
            "mr-IN": "चला बॉस, घर शोधूया! बजेटला धक्का बसू देऊ नका! ",
        },
        "cricket": {
            "en-IN": "And here comes the property search, straight down the middle! ",
            "hi-IN": "और ये रही प्रॉपर्टी सर्च की शानदार गेंद, सीधे बजट के बीचों-बीच! ",
            "mr-IN": "आणि ही आली प्रॉपर्टी सर्चची भन्नाट चेंडूफेक! ",
        },
        "luxury_agent": {
            "en-IN": "A refined property search, curated around your preferences. ",
            "hi-IN": "आपकी पसंद के अनुसार एक प्रीमियम प्रॉपर्टी खोज शुरू करते हैं। ",
            "mr-IN": "तुमच्या पसंतीनुसार प्रीमियम प्रॉपर्टी शोधूया. ",
        },
        "royal_judge": {
            "en-IN": "Order in the property court! The budget shall be respected. ",
            "hi-IN": "प्रॉपर्टी अदालत में खामोशी! बजट का पूरा सम्मान होगा। ",
            "mr-IN": "प्रॉपर्टी दरबारात शांतता! बजेटचा मान राखला जाईल. ",
        },
    }
    return openers.get(style, openers["luxury_agent"]).get(language, openers.get(style, openers["luxury_agent"])["en-IN"]) + text


def _build_voice_assistant_answer(question):
    """Answer from current SmartProperty AI values and recent live Indian listings."""
    q = str(question or "").casefold()
    recent = st.session_state.get("voice_last_results", [])
    current_city = str(globals().get("location", "your selected Indian city"))
    current_type = str(globals().get("property_type", "property"))
    current_price = float(globals().get("price_lakh", 0) or 0)
    predicted = float(globals().get("predicted_lakh", 0) or 0)
    area_sqft = int(globals().get("area", 0) or 0)
    rent = int(globals().get("monthly_rent", 0) or 0)
    gross_yield_value = float(globals().get("gross_yield", 0) or 0)

    if any(word in q for word in ("latest listing", "search result", "properties found", "show properties", "available properties", "listings")) and recent:
        lines = []
        for index, item in enumerate(recent[:3], start=1):
            lines.append(
                f"{index}. {item.get('title', 'Property listing')}, "
                f"{item.get('place', current_city)}. "
                f"Price: {item.get('price', 'not supplied')}. "
                f"Configuration: {item.get('bedrooms', 'not supplied')}."
            )
        return "Here are the latest property results from your India-only search. " + " ".join(lines)

    if any(word in q for word in ("emi", "loan", "afford", "home budget")):
        affordable_budget = globals().get("estimated_home_budget")
        monthly_emi = globals().get("estimated_emi")
        if affordable_budget is not None and monthly_emi is not None:
            return (
                f"Based on the values entered in your affordability calculator, "
                f"your estimated home budget is ₹{float(affordable_budget):,.0f}, "
                f"and the estimated monthly EMI is ₹{float(monthly_emi):,.0f}. "
                "These are estimates, not a bank loan approval."
            )
        return "Please complete the Home Affordability Calculator first. I can then read its estimated budget and EMI."

    if any(word in q for word in ("yield", "rental return", "rent return")):
        return (
            f"For the current dashboard property in {current_city}, the estimated monthly rent is "
            f"₹{rent:,.0f} and the gross rental yield is {gross_yield_value:.2f} percent. "
            "This is an estimate and does not include every ownership expense."
        )

    if any(word in q for word in ("area", "size", "square feet", "sq ft")):
        return f"The current dashboard uses an area of {area_sqft:,} square feet for the {current_type} in {current_city}."

    if any(word in q for word in ("where", "location", "city", "locality")):
        return f"The current dashboard property location is {current_city}, India."

    if any(word in q for word in ("price", "value", "cost", "expensive", "cheap")):
        answer = (
            f"The current dashboard asking price is ₹{current_price:,.2f} lakh. "
        )
        if predicted > 0:
            answer += f"The machine learning model estimates ₹{predicted:,.2f} lakh. "
        answer += "The model value is an estimate, not a verified market valuation."
        return answer

    return (
        f"Welcome to SmartProperty AI. The current dashboard is showing a {current_type} "
        f"in {current_city}, India, with an asking price of ₹{current_price:,.2f} lakh, "
        f"an area of {area_sqft:,} square feet and an estimated gross rental yield of "
        f"{gross_yield_value:.2f} percent. You can ask me about price, location, area, "
        "rental yield, recent search results or your home-loan estimate."
    )



def _find_listing_image(value, depth=0, image_context=False):
    """Find an HTTP(S) URL only when it belongs to a photo/image field."""
    if depth > 8:
        return None
    image_keys = {
        "image", "images", "imageurl", "image_url", "thumbnail",
        "coverimage", "cover_image", "photourl", "photo_url",
        "photos", "gallery", "media", "propertyimages", "property_images",
    }
    if isinstance(value, str):
        if image_context and value.startswith(("https://", "http://")):
            return value
        return None
    if isinstance(value, list):
        for item in value:
            found = _find_listing_image(item, depth + 1, image_context)
            if found:
                return found
    elif isinstance(value, dict):
        for key, item in value.items():
            normalized_key = str(key).replace("-", "_").casefold()
            compact_key = normalized_key.replace("_", "")
            is_image_field = (
                normalized_key in image_keys
                or compact_key in {k.replace("_", "") for k in image_keys}
            )
            found = _find_listing_image(item, depth + 1, image_context or is_image_field)
            if found:
                return found
    return None


async def _squareyards_call_async(tool_name, arguments):
    """Call Square Yards' public, read-only MCP endpoint (no API key required)."""
    from mcp import ClientSession
    from mcp.client.streamable_http import streamablehttp_client

    async with streamablehttp_client(SQUAREYARDS_MCP_URL) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(tool_name, arguments=arguments)

            if getattr(result, "isError", False):
                messages = [getattr(item, "text", "") for item in (result.content or [])]
                raise RuntimeError("; ".join(message for message in messages if message) or "Square Yards returned an error.")

            structured = getattr(result, "structuredContent", None)
            if structured is not None:
                return structured

            for item in (result.content or []):
                item_text = getattr(item, "text", None)
                if item_text:
                    try:
                        return json.loads(item_text)
                    except json.JSONDecodeError:
                        return {"message": item_text}
            return {}


@st.cache_data(ttl=900, show_spinner=False)
def squareyards_search(tool_name, arguments_json):
    """Cache identical searches for 15 minutes to avoid unnecessary requests."""
    arguments = json.loads(arguments_json)
    return asyncio.run(_squareyards_call_async(tool_name, arguments))


@st.cache_data(ttl=900, show_spinner=False)
def squareyards_listing_details(property_id):
    """Fetch one listing's full record so its genuine photo can be displayed if supplied."""
    return asyncio.run(_squareyards_call_async(
        "get_entity_details",
        {"entity": "listing", "id": str(property_id)}
    ))



UNTERA_API_BASE = "https://api.untera.io/api/v1"


def get_untera_api_key():
    """Read the API key from Streamlit Secrets; never hard-code it."""
    try:
        return st.secrets.get("UNTERA_API_KEY", "")
    except Exception:
        return ""


def untera_search(country_code, location_text, transaction, min_price, max_price,
                  min_beds, page_size, _cache_version="v1"):
    """Search Untera listings. The API key is read at request time from Secrets."""
    api_key = get_untera_api_key()
    if not api_key:
        raise RuntimeError(
            "Untera API key not found. Add UNTERA_API_KEY in Streamlit Cloud → "
            "App settings → Secrets, then redeploy."
        )

    params = {
        "country": country_code.upper(),
        "page": 1,
        "pageSize": min(50, max(1, int(page_size))),
    }
    if location_text:
        params["location"] = location_text
    if transaction:
        params["transaction"] = transaction
    if min_price is not None:
        params["minPrice"] = int(min_price)
    if max_price is not None:
        params["maxPrice"] = int(max_price)
    if min_beds is not None:
        params["minBeds"] = int(min_beds)

    url = f"{UNTERA_API_BASE}/listings/search?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(
        url,
        headers={
            "X-API-Key": api_key,
            "Accept": "application/json",
            "User-Agent": "SmartPropertyAI/1.0",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")[:500]
        if error.code == 401:
            raise RuntimeError("Untera rejected the API key (401). Check UNTERA_API_KEY in Streamlit Secrets.") from error
        if error.code == 429:
            raise RuntimeError("Untera rate limit reached (429). Wait a little and try again.") from error
        raise RuntimeError(f"Untera API returned HTTP {error.code}: {detail}") from error
    except TimeoutError as error:
        raise RuntimeError("Untera took too long to respond. Please retry.") from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"Could not connect to Untera: {error.reason}") from error

    if not isinstance(payload, dict):
        raise RuntimeError("Untera returned an unexpected response format.")
    if payload.get("error"):
        err = payload["error"]
        if isinstance(err, dict):
            raise RuntimeError(str(err.get("message") or err.get("code") or err))
        raise RuntimeError(str(err))
    return payload


@st.cache_data(ttl=3600, show_spinner=False)
def untera_listing_details(listing_id):
    """Fetch a listing's detail record as a fallback when search has no photo URL."""
    api_key = get_untera_api_key()
    if not api_key or not listing_id:
        return {}

    safe_id = urllib.parse.quote(str(listing_id), safe="")
    url = f"{UNTERA_API_BASE}/listings/{safe_id}"
    request = urllib.request.Request(
        url,
        headers={
            "X-API-Key": api_key,
            "Accept": "application/json",
            "User-Agent": "SmartPropertyAI/1.0",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
        return payload if isinstance(payload, (dict, list)) else {}
    except Exception:
        # A detail lookup must never break the main property search.
        return {}


def _first_value(record, *keys):
    for key in keys:
        value = record.get(key)
        if value not in (None, "", [], {}):
            return value
    return None



def _live_number(value):
    """Extract a numeric value from API fields such as '1,250 sq ft'."""
    if value in (None, "", "N/A", "Not available"):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    match = re.search(r"-?\d[\d,]*(?:\.\d+)?", str(value))
    if not match:
        return None
    try:
        return float(match.group(0).replace(",", ""))
    except ValueError:
        return None


def _live_price_lakh(record):
    """Convert a sale listing's price fields to INR lakh without using CSV defaults."""
    raw = _first_value(record, "priceText", "price_text", "askingPrice", "asking_price", "price", "amount")
    if raw is None:
        return None
    if isinstance(raw, (int, float)):
        number = float(raw)
        # Provider numeric amounts are normally rupees; smaller values are treated as lakh.
        return number / 100000 if number >= 100000 else number
    text = str(raw).strip().replace(",", "")
    number = _live_number(text)
    if number is None:
        return None
    lowered = text.casefold()
    if any(token in lowered for token in ("crore", " crores", " cr")):
        return number * 100
    if any(token in lowered for token in ("lakh", " lakhs", " lac", " lacs")) or re.search(r"\bL\b", text, re.I):
        return number
    if "₹" in text or "inr" in lowered or "rs." in lowered or "rupee" in lowered:
        return number / 100000 if number >= 100000 else number
    return number / 100000 if number >= 100000 else number


def _normalise_live_listing(record, fallback_location=""):
    """Map provider listing fields into one dashboard schema."""
    if not isinstance(record, dict):
        record = {}
    title = _first_value(record, "title", "name", "propertyName", "property_name") or "Live property listing"
    city = _first_value(record, "city", "locality", "address", "location") or fallback_location or "Live search area"
    prop_type = _first_value(record, "propertyType", "property_type", "type", "propertyCategory") or "Property"
    transaction = str(_first_value(record, "listingType", "listing_type", "transaction", "purpose") or "Sale").casefold()
    is_rent = "rent" in transaction or "lease" in transaction
    raw_price = _first_value(record, "priceText", "price_text", "askingPrice", "asking_price", "price", "amount")
    price_lakh = None if is_rent else _live_price_lakh(record)
    rent_value = _live_number(_first_value(record, "monthlyRent", "monthly_rent", "rentAmount", "rent_amount", "monthlyPrice"))
    if is_rent and rent_value is None:
        rent_value = _live_number(raw_price)
    area_raw = _first_value(record, "areaSqft", "area_sqft", "builtUpAreaSqft", "carpetAreaSqft", "superBuiltUpAreaSqft", "areaText", "area", "size")
    area_sqft = _live_number(area_raw)
    if area_sqft is not None and isinstance(area_raw, str) and re.search(r"m(?:²|2|\s*sq\.?\s*m)", area_raw, re.I):
        area_sqft *= 10.7639
    bedrooms = _live_number(_first_value(record, "bhk", "bedrooms", "beds", "bedroomCount"))
    age = _live_number(_first_value(record, "buildingAge", "building_age", "propertyAge", "age"))
    price_per_sqft = (price_lakh * 100000 / area_sqft) if price_lakh and area_sqft and area_sqft > 0 else None
    gross_yield = ((rent_value * 12) / (price_lakh * 100000) * 100) if rent_value and price_lakh and price_lakh > 0 else None
    return {
        "property_name": str(title), "location": str(city), "city": str(city),
        "property_type": str(prop_type), "price_lakh": price_lakh,
        "area_sqft": area_sqft, "monthly_rent": rent_value,
        "building_age": age, "bedrooms": bedrooms,
        "price_per_sqft": price_per_sqft, "gross_yield": gross_yield,
        "listing_type": "For rent" if is_rent else "For sale",
        "price_display": str(raw_price) if raw_price is not None else "Not supplied",
        "listing_id": _first_value(record, "id", "propertyId", "propertyid", "listing_id", "listingId"),
    }


def _listing_image_urls(record):
    """Extract genuine provider photo URLs, including Untera's documented images[] field."""
    image_keys = {
        "image", "images", "imageurl", "imageurls", "image_url", "photo", "photos",
        "photourl", "photourls", "photo_url", "picture", "pictures", "pictureurl",
        "picture_url", "thumbnail", "thumbnailurl", "thumbnail_url", "cover",
        "coverimage", "cover_image", "primaryimage", "primary_image", "mainimage",
        "main_image", "propertyimage", "propertyimages", "property_image",
        "listingimage", "listingimages", "listing_image", "media", "gallery",
        "galleryimages", "gallery_images",
    }
    url_keys = {
        "url", "src", "href", "secure_url", "original", "original_url",
        "large", "medium", "full", "image_url", "imageurl", "photo_url", "photourl",
    }
    image_keys = {re.sub(r"[^a-z0-9]", "", k.casefold()) for k in image_keys}
    url_keys = {re.sub(r"[^a-z0-9]", "", k.casefold()) for k in url_keys}
    found, seen = [], set()

    def add(candidate):
        if not isinstance(candidate, str):
            return
        candidate = candidate.strip()
        # Some feeds return protocol-relative CDN URLs.
        if candidate.startswith("//"):
            candidate = "https:" + candidate
        if not candidate.startswith(("https://", "http://")):
            return
        if candidate not in seen:
            seen.add(candidate)
            found.append(candidate)

    def walk(value, image_context=False, depth=0):
        if depth > 16:
            return
        if isinstance(value, str):
            if image_context:
                add(value)
        elif isinstance(value, (list, tuple)):
            for child in value:
                walk(child, image_context, depth + 1)
        elif isinstance(value, dict):
            for key, child in value.items():
                normalized = re.sub(r"[^a-z0-9]", "", str(key).casefold())
                child_is_photo = image_context or normalized in image_keys
                # Handles Untera images[] strings and objects such as
                # {"url": "..."} / {"imageUrl": "..."}.
                if child_is_photo or (image_context and normalized in url_keys):
                    walk(child, child_is_photo or normalized in url_keys, depth + 1)

    if isinstance(record, dict):
        # Explicitly prioritize the documented Untera field before generic nesting.
        for key in ("images", "image", "imageUrl", "image_url", "photos", "photoUrl", "photo_url"):
            if key in record:
                walk(record[key], True, 0)
    walk(record)
    return found


@st.cache_data(ttl=3600, max_entries=256, show_spinner=False)
def _download_listing_photo(image_url):
    """Fetch a provider-hosted photo as bytes so Streamlit does not rely on remote rendering."""
    if not isinstance(image_url, str) or not image_url.startswith(("https://", "http://")):
        return None
    request = urllib.request.Request(
        image_url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; SmartPropertyAI/1.0)",
            "Accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            content_type = response.headers.get_content_type().lower()
            if not content_type.startswith("image/"):
                return None
            image_bytes = response.read(8 * 1024 * 1024 + 1)
            if len(image_bytes) > 8 * 1024 * 1024 or not image_bytes:
                return None
            return image_bytes
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        return None


def _untera_image(record):
    """Return the first genuine photo URL supplied in an Untera listing record."""
    urls = _listing_image_urls(record)
    return urls[0] if urls else None



# ==========================================
# FREE PROPERTY PHOTO DISCOVERY (OPENVERSE)
# ==========================================
# Listing-provider images always have priority. Openverse is a free,
# openly-licensed secondary source. Its images are labelled as references,
# never misrepresented as verified photos of the exact property.

@st.cache_data(ttl=86400, max_entries=300, show_spinner=False)
def _openverse_image_search(query):
    """Search Openverse anonymously; no Google Cloud billing or API key needed."""
    query = re.sub(r"\s+", " ", str(query or "")).strip()[:200]
    if not query:
        return []

    params = {
        "q": query,
        "page_size": 10,
        "license": "cc0,by,by-sa",
        "category": "photograph",
        "filter_dead": "true",
    }
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "SmartPropertyAI/1.0 (openly licensed property photo search)",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            payload = json.loads(response.read().decode("utf-8"))
        results = payload.get("results", []) if isinstance(payload, dict) else []
        return [item for item in results if isinstance(item, dict)]
    except (urllib.error.URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError):
        return []


def _photo_search_tokens(value):
    """Create meaningful matching terms from property and locality text."""
    stop_words = {
        "buy", "sale", "rent", "for", "bed", "beds", "bedroom", "bedrooms",
        "bhk", "property", "properties", "listing", "residential", "apartment",
        "flat", "villa", "house", "home", "office", "space", "the", "and",
        "in", "at", "of", "to", "with", "near", "unit", "sqm", "sqft",
    }
    words = re.findall(r"[a-z0-9]+", str(value or "").casefold())
    return {word for word in words if len(word) >= 3 and word not in stop_words}


def _openverse_photo_candidates(title, place, city, country):
    """
    Return carefully matched, openly licensed reference images.
    Match tier 1 uses building/listing + locality terms.
    Match tier 2 uses locality + architecture terms and is labelled as an area reference.
    """
    location_text = " ".join(str(part) for part in (place, city, country) if part)
    title_tokens = _photo_search_tokens(title)
    location_tokens = _photo_search_tokens(location_text)
    if not title_tokens and not location_tokens:
        return [], None

    exact_query = " ".join(str(part) for part in (title, place, city, country) if part)
    exact_results = _openverse_image_search(exact_query)
    matched = []
    for item in exact_results:
        searchable = " ".join([
            str(item.get("title") or ""),
            " ".join(
                str(tag.get("name") or "") if isinstance(tag, dict) else str(tag)
                for tag in (item.get("tags") or [])
            ),
        ])
        result_tokens = _photo_search_tokens(searchable)
        location_hits = result_tokens.intersection(location_tokens)
        all_hits = result_tokens.intersection(title_tokens.union(location_tokens))
        # Require at least two meaningful matches, including one location term.
        if len(all_hits) >= 2 and location_hits:
            matched.append(item)
    if matched:
        return matched[:5], "building_or_locality_match"

    # A broader locality photograph may be useful, but must be visibly labelled
    # as an area reference and must match the location plus a building term.
    locality_query = " ".join(str(part) for part in (
        place, city, country, "residential building architecture"
    ) if part)
    locality_results = _openverse_image_search(locality_query)
    architecture_terms = {
        "building", "architecture", "apartment", "residential", "house",
        "villa", "tower", "condominium", "home", "exterior",
    }
    area_matches = []
    for item in locality_results:
        searchable = " ".join([
            str(item.get("title") or ""),
            " ".join(
                str(tag.get("name") or "") if isinstance(tag, dict) else str(tag)
                for tag in (item.get("tags") or [])
            ),
        ])
        result_tokens = _photo_search_tokens(searchable)
        if result_tokens.intersection(location_tokens) and result_tokens.intersection(architecture_terms):
            area_matches.append(item)
    return area_matches[:5], "locality_reference" if area_matches else None



# ==========================================
# WIKIMEDIA COMMONS PHOTO FALLBACK (FREE)
# ==========================================
# No API key, Google Cloud account, billing account or card is required.
# Results are contextual locality/building references, never claimed to be
# the exact listing unless the listing provider itself supplied the photo.

@st.cache_data(ttl=86400, max_entries=300, show_spinner=False)
def _wikimedia_commons_search(query):
    query = re.sub(r"\\s+", " ", str(query or "")).strip()[:180]
    if not query:
        return []

    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": 6,
        "gsrlimit": 12,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 1000,
        "format": "json",
        "origin": "*",
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "SmartPropertyAI/1.0 (photo discovery; contact: project owner)",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError):
        return []

    pages = (payload.get("query") or {}).get("pages") or {}
    results = []
    for page in pages.values():
        image_info = (page.get("imageinfo") or [{}])[0]
        metadata = image_info.get("extmetadata") or {}

        def metadata_value(key, default="Not listed"):
            raw = metadata.get(key, {})
            value = raw.get("value") if isinstance(raw, dict) else None
            if not value:
                return default
            return re.sub(r"<[^>]+>", "", str(value)).strip()[:250]

        image_url = image_info.get("thumburl") or image_info.get("url")
        if not isinstance(image_url, str) or not image_url.startswith("https://"):
            continue

        page_title = str(page.get("title") or "Wikimedia Commons image")
        results.append({
            "title": page_title,
            "thumbnail": image_url,
            "url": image_info.get("url") or image_url,
            "creator": metadata_value("Artist"),
            "license": metadata_value("LicenseShortName"),
            "foreign_landing_url": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(page_title.replace(" ", "_")),
            "description": metadata_value("ImageDescription", ""),
            "source": "Wikimedia Commons",
        })
    return results


def _wikimedia_photo_candidates(title, place, city, country):
    """Find non-duplicate Commons images with an explicit locality match."""
    local_terms = _photo_search_tokens(" ".join(str(x) for x in (place, city) if x))
    if not local_terms:
        return []

    queries = []
    for query in (
        f"{title} {place} {city}",
        f"{place} {city} residential building architecture",
        f"{city} {country} apartment building architecture",
    ):
        query = re.sub(r"\\s+", " ", query).strip()
        if query and query.casefold() not in {q.casefold() for q in queries}:
            queries.append(query)

    architecture_terms = {
        "building", "architecture", "apartment", "residential", "house",
        "villa", "tower", "condominium", "home", "exterior", "skyline",
        "skyscraper", "facade", "real", "estate",
    }
    ranked = []
    seen = set()
    for query in queries:
        for candidate in _wikimedia_commons_search(query):
            candidate_url = candidate.get("thumbnail") or candidate.get("url")
            if not candidate_url or candidate_url in seen:
                continue
            searchable = " ".join((
                str(candidate.get("title") or ""),
                str(candidate.get("description") or ""),
            ))
            result_tokens = _photo_search_tokens(searchable)
            locality_hits = result_tokens.intersection(local_terms)
            architecture_hits = result_tokens.intersection(architecture_terms)
            # The API query already asks for architecture/property images.
            # Requiring the image's title/description to repeat an architecture
            # keyword was too strict and caused empty cards for many localities.
            # Require a real locality token instead; never accept country-only hits.
            if locality_hits:
                seen.add(candidate_url)
                ranked.append((len(locality_hits) * 3 + len(architecture_hits), candidate))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [candidate for _, candidate in ranked[:5]]


def _country_code_from_label(country_label):
    """Country label to ISO-3166 alpha-2 code for Untera."""
    country_codes = {
        "United Arab Emirates": "AE", "UAE": "AE", "United States": "US",
        "USA": "US", "United Kingdom": "GB", "UK": "GB", "Canada": "CA",
        "Australia": "AU", "Singapore": "SG", "Portugal": "PT", "Spain": "ES",
        "Italy": "IT", "France": "FR", "Germany": "DE", "Netherlands": "NL",
        "Greece": "GR", "Turkey": "TR", "Türkiye": "TR", "Thailand": "TH",
        "Japan": "JP", "Indonesia": "ID", "Malaysia": "MY", "Mexico": "MX",
        "Brazil": "BR", "South Africa": "ZA", "New Zealand": "NZ",
        "Ireland": "IE", "Switzerland": "CH", "Austria": "AT", "Belgium": "BE",
        "Cyprus": "CY", "Croatia": "HR", "Poland": "PL", "Czechia": "CZ",
        "Czech Republic": "CZ", "Sweden": "SE", "Norway": "NO", "Denmark": "DK",
        "Finland": "FI", "Romania": "RO", "Bulgaria": "BG", "Hungary": "HU",
        "Philippines": "PH", "Vietnam": "VN", "Sri Lanka": "LK",
        "Saudi Arabia": "SA", "Qatar": "QA", "Oman": "OM", "Bahrain": "BH",
        "India": "IN",
    }
    return country_codes.get(country_label, "")


def _extract_squareyards_rows(payload, preferred_keys):
    """Handle MCP structured output and JSON/text-wrapped output safely."""
    if not isinstance(payload, dict):
        return []
    for key in preferred_keys:
        value = payload.get(key)
        if isinstance(value, list):
            return value
    # Some MCP servers wrap the useful response in a result/data property.
    for key in ("data", "result", "structuredContent"):
        nested = payload.get(key)
        if isinstance(nested, dict):
            rows = _extract_squareyards_rows(nested, preferred_keys)
            if rows:
                return rows
    return []


def _location_compare_key(value):
    """Create a conservative comparison key for Indian place names."""
    value = str(value or "").strip().casefold()
    value = re.sub(r"[^\w\s]", " ", value, flags=re.UNICODE)
    value = re.sub(r"\s+", " ", value).strip()
    aliases = {
        "bangalore": "bengaluru", "benguluru": "bengaluru",
        "gurgaon": "gurugram", "bombay": "mumbai", "madras": "chennai",
        "calcutta": "kolkata", "aurangabad": "chhatrapati sambhajinagar",
        "laddakh": "ladakh",
    }
    return aliases.get(value, value)


def _squareyards_resolve_location(location_text):
    """Resolve an exact city/locality/micromarket before requesting listings.

    Square Yards documents search_entities as the place resolver. When it returns
    an exact entity with forProperties IDs, those IDs are used to avoid a fuzzy
    nearby-city fallback. If no exact entity exists, keep the user's free-text
    location and let search_properties attempt its documented resolver.
    """
    query = normalize_squareyards_location(location_text)
    try:
        payload = squareyards_search(
            "search_entities",
            json.dumps({
                "q": query,
                "entityType": "city,locality,micromarket",
                "size": 10,
            }, sort_keys=True),
        )
    except Exception:
        # Preserve the original free-text search if entity resolution is temporarily unavailable.
        return query, {}, query
    entities = _extract_squareyards_rows(payload, ["entities", "results"])
    query_key = _location_compare_key(query)
    exact = []
    fuzzy_candidates = []
    from difflib import SequenceMatcher
    for entity in entities:
        if not isinstance(entity, dict):
            continue
        name = _first_value(entity, "name", "displayName", "label", "title")
        name_key = _location_compare_key(name)
        if name_key == query_key:
            exact.append(entity)
        elif name_key and query_key:
            similarity = SequenceMatcher(None, name_key, query_key).ratio()
            if similarity >= 0.90:
                fuzzy_candidates.append((similarity, entity))

    # Accept a spelling/transliteration correction only when there is one clear,
    # near-identical match; do not silently turn a place into a nearby city.
    if not exact and fuzzy_candidates:
        fuzzy_candidates.sort(key=lambda item: item[0], reverse=True)
        best_score, best_entity = fuzzy_candidates[0]
        second_score = fuzzy_candidates[1][0] if len(fuzzy_candidates) > 1 else 0
        if best_score >= 0.90 and best_score - second_score >= 0.04:
            exact = [best_entity]

    # Prefer the narrowest exact entity: locality, then micromarket, then city.
    priority = {"locality": 0, "micromarket": 1, "city": 2}
    exact.sort(key=lambda item: priority.get(str(item.get("type", "")).casefold(), 9))
    for entity in exact:
        scope = entity.get("forProperties")
        if isinstance(scope, dict) and any(v not in (None, "", 0) for v in scope.values()):
            clean_scope = {k: v for k, v in scope.items() if v not in (None, "", 0)}
            return query, clean_scope, str(_first_value(entity, "name") or query)

    return query, {}, query


def _listing_matches_requested_location(record, requested_location):
    """Reject fuzzy results that belong to a different city/locality."""
    query = _location_compare_key(requested_location)
    if not query:
        return True
    fields = (
        "locality", "subLocality", "sub_locality", "subLocalityName",
        "microMarket", "micro_market", "city", "cityName", "address",
        "location", "state", "stateName", "region", "district",
    )
    values = [_location_compare_key(record.get(key)) for key in fields if record.get(key)]
    # Exact field match is safest. A full phrase match is also valid for address
    # and locality fields (e.g. "Kharghar, Navi Mumbai").
    for key in fields:
        value = _location_compare_key(record.get(key))
        if value == query:
            return True
        if key in ("locality", "subLocality", "sub_locality", "subLocalityName", "address", "location"):
            if value and re.search(rf"(?<![\w]){re.escape(query)}(?![\w])", value):
                return True
    return False




# ============================================================
# SMARTPROPERTY AI | REFERENCE-MATCHED HERO
# ============================================================
# The supplied reference artwork is embedded below as a PNG.
# This preserves the original forest, house, glass navigation,
# headline, and visual proportions without external image URLs.
#
# EDITING GUIDE
# - The image is a visual layer, not a collection of HTML widgets.
# - The transparent links below are positioned in percentages.
# - left/top locate a link; width/height define its hit area.
# - Keep the link coordinates aligned with the reference image.
# - The target IDs correspond to sections further down this file.
# - Voice Search currently opens the property-search section.
# - Account settings and notifications are not implemented here.
# - Text and statistics inside the artwork are not live values.
# ============================================================
_sp_hero_html = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;padding:0;background:transparent;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#f4f8ff}
.hero{position:relative;isolation:isolate;overflow:hidden;width:100%;aspect-ratio:16/9;min-height:520px;border:1px solid rgba(220,239,255,.32);border-radius:28px;background:radial-gradient(ellipse at 73% 46%,rgba(112,183,235,.35),transparent 36%),radial-gradient(ellipse at 12% 100%,rgba(74,145,204,.22),transparent 42%),linear-gradient(135deg,#0d1b2c 0%,#18334b 52%,#10253a 100%);box-shadow:0 28px 80px rgba(8,27,48,.28),inset 0 1px 0 rgba(255,255,255,.24)}
.hero:before,.hero:after{content:"";position:absolute;z-index:-1;border:1px solid rgba(190,224,255,.12);border-radius:50%;pointer-events:none}.hero:before{width:70%;aspect-ratio:1;right:-14%;top:-44%;box-shadow:0 0 90px rgba(132,195,239,.16),inset 0 0 70px rgba(132,195,239,.08);animation:orbit 28s linear infinite}.hero:after{width:54%;aspect-ratio:1;left:34%;bottom:-66%;box-shadow:0 0 80px rgba(132,195,239,.12);animation:orbit 36s linear infinite reverse}
.topbar{position:absolute;left:4%;right:4%;top:5%;height:58px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;border:1px solid rgba(230,244,255,.22);border-radius:22px;background:linear-gradient(120deg,rgba(255,255,255,.16),rgba(255,255,255,.055));backdrop-filter:blur(22px) saturate(150%);box-shadow:0 10px 35px rgba(0,0,0,.15),inset 0 1px 0 rgba(255,255,255,.16)}
.brand{font-weight:750;letter-spacing:.01em;font-size:15px;display:flex;align-items:center;gap:10px}.brand-mark{display:grid;place-items:center;width:30px;height:30px;border-radius:10px;background:linear-gradient(145deg,#c6e8ff,#6aa9d7);color:#102c45;box-shadow:0 5px 18px rgba(117,184,231,.25)}
.nav{display:flex;gap:8px;align-items:center}.nav a{color:#eaf5ff;text-decoration:none;font-size:12px;padding:10px 14px;border-radius:13px;border:1px solid transparent;transition:.25s}.nav a:hover,.nav a.active{background:linear-gradient(130deg,rgba(198,231,255,.22),rgba(255,255,255,.07));border-color:rgba(210,237,255,.26);box-shadow:0 0 24px rgba(145,203,243,.16);transform:translateY(-1px)}
.copy{position:absolute;left:5.5%;top:27%;width:42%;z-index:2}.eyebrow{display:inline-flex;align-items:center;gap:9px;padding:9px 14px;border-radius:999px;border:1px solid rgba(208,235,255,.24);background:rgba(205,231,255,.10);font-size:10px;font-weight:750;letter-spacing:.18em;color:#c7e5ff}.dot{width:7px;height:7px;border-radius:50%;background:#9ed8ff;box-shadow:0 0 14px #8bcaff}.copy h1{margin:24px 0 16px;font-size:clamp(36px,5.2vw,72px);line-height:.99;letter-spacing:-.065em;font-weight:760;color:#f5f9ff}.copy h1 span{display:block;color:#a9d6f7;text-shadow:0 8px 35px rgba(115,184,231,.22)}.copy p{max-width:440px;color:#c4d9ea;font-size:clamp(13px,1.35vw,17px);line-height:1.65;margin:0 0 22px}.chips{display:flex;gap:9px;flex-wrap:wrap}.chips span{padding:9px 13px;border-radius:999px;background:rgba(220,239,255,.09);border:1px solid rgba(220,239,255,.18);color:#d9ecfb;font-size:11px}
.house-wrap{position:absolute;right:3.5%;top:20%;width:51%;height:70%;display:grid;place-items:center;perspective:1100px;animation:float 6s ease-in-out infinite}.house{width:100%;max-width:620px;filter:drop-shadow(0 28px 30px rgba(0,0,0,.34));transform:rotateY(-9deg) rotateX(3deg);transform-origin:center;animation:houseGlow 5s ease-in-out infinite alternate}.house .glass{fill:url(#glass);stroke:#e2f3ff;stroke-width:4}.house .wall{fill:url(#wall);stroke:#d6ecff;stroke-width:3}.house .roof{fill:url(#roof);stroke:#eff8ff;stroke-width:4}.house .window{fill:url(#window);stroke:#e8f6ff;stroke-width:7}.house .base{fill:#779ab8;stroke:#b8d8f2;stroke-width:3}.house .line{stroke:#e8f6ff;stroke-width:3;opacity:.7;fill:none}
.float-card{position:absolute;right:4.5%;top:29%;width:19%;min-width:150px;padding:15px 14px;border-radius:22px;border:1px solid rgba(224,242,255,.26);background:linear-gradient(145deg,rgba(229,244,255,.20),rgba(207,231,251,.07));backdrop-filter:blur(22px) saturate(150%);box-shadow:0 18px 45px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.2);animation:float 7s ease-in-out infinite reverse}.float-card b{display:block;font-size:12px;margin-bottom:12px;color:#f4f9ff}.float-card a{display:flex;align-items:center;gap:8px;padding:10px 8px;border-radius:12px;text-decoration:none;color:#d9eaf8;font-size:11px;transition:.22s}.float-card a:hover{background:rgba(210,237,255,.18);transform:translateX(3px)}.float-card a:first-of-type{background:rgba(186,225,255,.19);border:1px solid rgba(222,242,255,.24)}
.stats{position:absolute;left:5.5%;right:5.5%;bottom:7%;display:grid;grid-template-columns:repeat(4,1fr);padding:14px 10px;border:1px solid rgba(220,239,255,.24);border-radius:20px;background:linear-gradient(120deg,rgba(255,255,255,.15),rgba(255,255,255,.055));backdrop-filter:blur(20px);box-shadow:inset 0 1px 0 rgba(255,255,255,.18)}.stat{text-align:center;border-right:1px solid rgba(225,241,255,.2)}.stat:last-child{border:0}.stat strong{display:block;font-size:clamp(16px,2vw,24px);color:#f4f9ff}.stat small{font-size:10px;color:#c4d9ea}
.hot{position:absolute;display:block;z-index:5;border-radius:12px;outline-offset:3px}.hot:focus-visible{outline:3px solid #c4e6ff}.hot:hover{background:rgba(210,238,255,.06)}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}@keyframes orbit{to{transform:rotate(360deg)}}@keyframes houseGlow{from{filter:drop-shadow(0 22px 25px rgba(0,0,0,.30))}to{filter:drop-shadow(0 28px 36px rgba(123,192,238,.22))}}
@media(max-width:760px){.hero{min-height:700px;aspect-ratio:auto;border-radius:20px}.topbar{height:auto;min-height:54px;left:3%;right:3%;padding:9px 12px}.nav a{font-size:10px;padding:8px}.nav a:nth-child(3){display:none}.copy{left:7%;top:17%;width:86%}.copy h1{font-size:clamp(38px,10vw,58px);margin:17px 0 10px}.copy p{max-width:95%;font-size:13px}.house-wrap{top:43%;right:2%;width:88%;height:38%}.float-card{display:none}.stats{left:4%;right:4%;bottom:4%;grid-template-columns:repeat(2,1fr);gap:10px;padding:12px}.stat:nth-child(2){border:0}.stat strong{font-size:18px}}
@media(prefers-reduced-motion:reduce){.hero:before,.hero:after,.house-wrap,.house{animation:none!important}}
</style></head><body><section class="hero" aria-label="SmartProperty AI — blue glass property discovery">
<header class="topbar"><div class="brand"><span class="brand-mark">⌂</span> SmartProperty AI</div><nav class="nav"><a class="active" href="#live-properties" target="_parent">Properties</a><a href="#ai-insights" target="_parent">AI Insights</a><a href="#affordability" target="_parent">Affordability</a><a href="#investment-analysis" target="_parent">Investment</a></nav></header>
<div class="copy"><div class="eyebrow"><i class="dot"></i> DISCOVER · ANALYSE · INVEST</div><h1>Find your place <span>to call home.</span></h1><p>Discover properties, explore AI insights and make smarter real estate decisions across India.</p><div class="chips"><span>AI powered</span><span>Property discovery</span><span>Smart investment</span></div></div>
<div class="house-wrap"><svg class="house" viewBox="0 0 720 560" role="img" aria-label="Isometric modern blue glass house"><defs><linearGradient id="roof" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e5f3ff"/><stop offset="1" stop-color="#668eaf"/></linearGradient><linearGradient id="wall" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#c5e2f8"/><stop offset="1" stop-color="#527b9d"/></linearGradient><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#d9f0ff"/><stop offset="1" stop-color="#527fa4"/></linearGradient><linearGradient id="window" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e8f8ff"/><stop offset=".4" stop-color="#7ec1ed"/><stop offset="1" stop-color="#285777"/></linearGradient></defs><ellipse cx="370" cy="485" rx="270" ry="35" fill="#081b2c" opacity=".35"/><path class="base" d="M75 395 360 270 660 385 365 520Z"/><path class="wall" d="M180 255 365 170 555 250 365 335Z"/><path class="wall" d="M180 255 365 335 365 455 180 375Z"/><path class="glass" d="M365 335 555 250 555 370 365 455Z"/><path class="roof" d="M145 245 365 145 590 240 365 345Z"/><path class="roof" d="M240 145 365 82 500 137 365 205Z"/><path class="wall" d="M240 145 365 205 365 275 240 220Z"/><path class="glass" d="M365 205 500 137 500 210 365 275Z"/><path class="window" d="M210 280 275 309 275 385 210 356Z"/><path class="window" d="M292 318 345 342 345 420 292 397Z"/><path class="window" d="M395 350 445 328 445 415 395 438Z"/><path class="window" d="M463 320 525 292 525 376 463 405Z"/><path class="window" d="M270 157 315 178 315 220 270 199Z"/><path class="window" d="M405 185 465 155 465 198 405 229Z"/><path d="M350 352 385 337 385 450 350 465Z" fill="#183b57" stroke="#dcefff" stroke-width="4"/><path class="line" d="M180 255 365 335 555 250M145 245 365 145 590 240M240 145 365 82 500 137"/></svg></div>
<aside class="float-card"><b>Explore SmartProperty</b><a href="#live-properties" target="_parent">⌂　Property Search　›</a><a href="#ai-insights" target="_parent">✦　AI Insights　›</a><a href="#investment-analysis" target="_parent">▥　Sales Analytics　›</a><a href="#affordability" target="_parent">▦　Affordability　›</a></aside>
<div class="stats"><div class="stat"><strong>10K+</strong><small>Properties</small></div><div class="stat"><strong>500+</strong><small>Indian Cities</small></div><div class="stat"><strong>98%</strong><small>User Satisfaction</small></div><div class="stat"><strong>100%</strong><small>Trusted Platform</small></div></div>
<a class="hot" href="#live-properties" target="_parent" aria-label="Explore properties" style="left:4%;top:74%;width:36%;height:12%"></a>
</section></body></html>"""
# Scale the iframe to the artwork at desktop widths; extra space on narrower screens.
# Hero is rendered in the dashboard page below.



@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)

    required = [
        "property_name", "location", "property_type",
        "price_lakh", "area_sqft", "monthly_rent",
        "building_age"
    ]

    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing CSV columns: {', '.join(missing)}")

    df = df.dropna(subset=required).copy()
    df = df[df["area_sqft"] > 0].copy()

    # Detect common Indian cities from the locality/address text.
    # If no city is recognised, retain the supplied location instead of
    # incorrectly grouping every other Indian city under "Other".
    city_names = [
        "Mumbai", "Navi Mumbai", "Thane", "Panvel", "Pune", "Bengaluru",
        "Bangalore", "Hyderabad", "Chennai", "Delhi", "New Delhi", "Noida",
        "Greater Noida", "Gurugram", "Gurgaon", "Faridabad", "Ghaziabad",
        "Kolkata", "Ahmedabad", "Surat", "Vadodara", "Rajkot", "Jaipur",
        "Jodhpur", "Udaipur", "Indore", "Bhopal", "Nagpur", "Nashik",
        "Aurangabad", "Chhatrapati Sambhajinagar", "Lucknow", "Kanpur",
        "Varanasi", "Prayagraj", "Agra", "Meerut", "Chandigarh", "Mohali",
        "Panchkula", "Ludhiana", "Amritsar", "Jalandhar", "Dehradun",
        "Haridwar", "Kochi", "Cochin", "Thiruvananthapuram", "Trivandrum",
        "Kozhikode", "Coimbatore", "Madurai", "Mysuru", "Mysore", "Mangaluru",
        "Mangalore", "Visakhapatnam", "Vizag", "Vijayawada", "Guntur",
        "Bhubaneswar", "Cuttack", "Patna", "Ranchi", "Jamshedpur", "Raipur",
        "Guwahati", "Shillong", "Imphal", "Siliguri", "Panaji", "Goa",
        "Vasai", "Virar", "Kalyan", "Dombivli", "Ulhasnagar", "Amravati",
        "Kolhapur", "Solapur", "Satara", "Nanded", "Jalgaon", "Akola"
    ]
    def detect_city(value):
        text = str(value).strip()
        lower = text.lower()
        # Prefer longer names first (e.g. Navi Mumbai before Mumbai).
        for city_name in sorted(city_names, key=len, reverse=True):
            if city_name.lower() in lower:
                if city_name == "Bangalore": return "Bengaluru"
                if city_name == "Gurgaon": return "Gurugram"
                if city_name == "Cochin": return "Kochi"
                if city_name == "Trivandrum": return "Thiruvananthapuram"
                if city_name == "Mysore": return "Mysuru"
                if city_name == "Mangalore": return "Mangaluru"
                if city_name == "Vizag": return "Visakhapatnam"
                return city_name
        return text if text else "Other"

    df["city"] = df["location"].apply(detect_city)
    return df



@st.cache_resource
def train_model(data):
    features = [
        "city", "property_type",
        "area_sqft", "building_age"
    ]

    transformer = ColumnTransformer([
        (
            "category",
            OneHotEncoder(handle_unknown="ignore"),
            ["city", "property_type"]
        ),
        (
            "numbers",
            "passthrough",
            ["area_sqft", "building_age"]
        )
    ])

    pipeline = Pipeline([
        ("preprocessor", transformer),
        ("model", RandomForestRegressor(
            n_estimators=100,
            random_state=42
        ))
    ])

    pipeline.fit(data[features], data["price_lakh"])
    return pipeline


try:
    properties = load_data()
except Exception as error:
    st.error(f"Could not load property data: {error}")
    st.stop()

if len(properties) < 5:
    st.error("Please add at least 5 valid sample properties.")
    st.stop()

model = train_model(properties)


# ==========================================
# SINGLE API-BASED PROPERTY EXPLORER
# The old CSV/manual Property Analysis sidebar has been removed.
# Existing dashboard analytics use a neutral sample record until a live API
# listing is selected from the Explore Properties results below.
# ==========================================

_default_property = properties.iloc[0]
location = str(_default_property.get("city", "Mumbai") or "Mumbai")
property_type = str(_default_property.get("property_type", "Apartment") or "Apartment")
price_lakh = float(_default_property.get("price_lakh", 120) or 120)
area = max(50, int(float(_default_property.get("area_sqft", 1000) or 1000)))
age = max(0, int(float(_default_property.get("building_age", 5) or 5)))
monthly_rent = max(0, int(float(_default_property.get("monthly_rent", 30000) or 30000)))
compare_location = True

# Selecting a live listing in the API results updates these dashboard values
# on the next Streamlit rerun.
_selected_live = st.session_state.get("selected_live_property", {})
_selected_is_international = (
    isinstance(_selected_live, dict) and bool(_selected_live.get("_is_international"))
)
_selected_listing_display = dict(_selected_live) if isinstance(_selected_live, dict) else {}
# Keep foreign-currency listings out of the INR-trained model inputs.
# Their listing details remain available for the dashboard selection notice.
if _selected_is_international:
    st.session_state.pop("selected_live_property", None)
    _selected_live = {}
    _selected_is_international = False
    _selected_listing_display = {}

if isinstance(_selected_live, dict) and _selected_live:
    _live_city = _selected_live.get("city") or _selected_live.get("locality") or _selected_live.get("location")
    if _live_city:
        location = str(_live_city)
    _live_type = _selected_live.get("propertyType") or _selected_live.get("property_type") or _selected_live.get("type")
    if _live_type:
        property_type = str(_live_type)
    _live_area = _selected_live.get("areaSqft") or _selected_live.get("area_sqft") or _selected_live.get("area")
    try:
        if _live_area:
            area = max(50, int(float(re.sub(r"[^0-9.]", "", str(_live_area)))))
    except (TypeError, ValueError):
        pass
    _live_age = _selected_live.get("buildingAge") or _selected_live.get("building_age") or _selected_live.get("age")
    try:
        if _live_age is not None:
            age = max(0, int(float(_live_age)))
    except (TypeError, ValueError):
        pass
    _live_price = None if _selected_is_international else (_selected_live.get("priceLakh") or _selected_live.get("price_lakh"))
    if _live_price is None:
        _price_raw = _selected_live.get("priceText") or _selected_live.get("price")
        if isinstance(_price_raw, (int, float)):
            _live_price = float(_price_raw) / 100000 if float(_price_raw) >= 100000 else float(_price_raw)
        elif _price_raw:
            _price_text = str(_price_raw).replace(",", "")
            _price_number = re.search(r"([0-9]+(?:\.[0-9]+)?)", _price_text)
            if _price_number:
                _price_value = float(_price_number.group(1))
                if "cr" in _price_text.lower() or "crore" in _price_text.lower():
                    _live_price = _price_value * 100
                elif "lakh" in _price_text.lower() or re.search(r"\bL\b", _price_text, re.I):
                    _live_price = _price_value
                elif "₹" in _price_text or "rs" in _price_text.lower():
                    _live_price = _price_value / 100000 if _price_value >= 100000 else _price_value
    try:
        if _live_price is not None:
            price_lakh = max(1.0, float(_live_price))
    except (TypeError, ValueError):
        pass
    _live_rent = _selected_live.get("monthlyRent") or _selected_live.get("monthly_rent")
    try:
        if _live_rent is not None:
            monthly_rent = max(0, int(float(_live_rent)))
        elif str(_selected_live.get("listingType", "")).lower() == "rent" and _live_price is not None:
            monthly_rent = max(0, int(float(_live_price) * 100000))
    except (TypeError, ValueError):
        pass

# Calculations
price_rupees = price_lakh * 100000
price_per_sqft = price_rupees / area
annual_rent = monthly_rent * 12
gross_yield = annual_rent / price_rupees * 100

selected_city = location

input_data = pd.DataFrame([{
    "city": selected_city,
    "property_type": property_type,
    "area_sqft": area,
    "building_age": age
}])


predicted_lakh = 0.0 if _selected_is_international else max(0, float(model.predict(input_data)[0]))
difference = price_lakh - predicted_lakh
difference_percent = (
    difference / predicted_lakh * 100
    if predicted_lakh > 0 else 0
)

# ==========================================
# PROFESSIONAL SMARTPROPERTY AI DASHBOARD
# ==========================================

# The standalone blue/white signature banner was removed; the new woodland glass hero is the single opening hero.

# Re-apply the blue-silver skin after legacy page styles so every dashboard
# section uses the landing-page palette. This is CSS-only; app logic is unchanged.
_sp_fullsite_skin = Path(__file__).with_name("landing-blue.css")
if _sp_fullsite_skin.is_file():
    st.markdown("<style>" + _sp_fullsite_skin.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)



# PAGE NAVIGATION — native tabs, no scrolling announcement ticker.
# All pages execute so existing calculations and shared state remain available.
if st.button("← Back to landing", key="sp_back_landing"):
    st.session_state["smartproperty_landing_entered"] = False
    st.rerun()

st.markdown("""
<style>
@keyframes sp-page-slide {
  from { opacity:0; transform:perspective(1100px) translate3d(24px,0,0) rotateY(-3deg); }
  to { opacity:1; transform:perspective(1100px) translate3d(0,0,0) rotateY(0); }
}
.stApp [data-baseweb="tab-panel"] {
  animation:sp-page-slide .65s cubic-bezier(.18,.75,.2,1) both;
  transform-origin:left center;
}
.stApp .stTabs [data-baseweb="tab"] { transition:background .25s, transform .25s; }
@media(prefers-reduced-motion:reduce) {
  .stApp [data-baseweb="tab-panel"] { animation:none !important; }
}
</style>
""", unsafe_allow_html=True)
# Video-inspired 3D page transitions (visual layer only).
# Native Streamlit tabs retain all existing widgets and calculations.
st.markdown("""
<style>
@keyframes sp-book-open {
  from { opacity:0; transform:perspective(1400px) translate3d(34px,0,0) rotateY(-7deg) scale(.985); filter:blur(3px); }
  to { opacity:1; transform:perspective(1400px) translate3d(0,0,0) rotateY(0) scale(1); filter:blur(0); }
}
.stApp [data-baseweb="tab-panel"] {
  transform-origin:left center;
  backface-visibility:hidden;
}
.stApp [data-baseweb="tab-panel"].sp-page-enter {
  animation:sp-book-open .72s cubic-bezier(.16,1,.3,1) both !important;
}
.stApp [data-baseweb="tab"] {
  transition:transform .3s ease, background .3s ease, box-shadow .3s ease !important;
}
.stApp [data-baseweb="tab"]:hover {
  transform:translateY(-2px);
}
@media(prefers-reduced-motion:reduce) {
  .stApp [data-baseweb="tab-panel"].sp-page-enter { animation:none!important; }
}
</style>
""", unsafe_allow_html=True)
st.components.v1.html("""
<script>
(function(){
 try {
  const w=window.parent, d=w.document;
  if(w.__spBookMotionInstalled) return;
  w.__spBookMotionInstalled=true;
  d.addEventListener('click', function(e){
    const tab=e.target.closest && e.target.closest('[role="tab"]');
    if(!tab) return;
    const id=tab.getAttribute('aria-controls');
    if(!id) return;
    w.requestAnimationFrame(()=>w.requestAnimationFrame(()=>{
      const panel=d.getElementById(id);
      if(!panel) return;
      panel.classList.remove('sp-page-enter');
      void panel.offsetWidth;
      panel.classList.add('sp-page-enter');
    }));
  },true);
 } catch(e) {}
})();
</script>
""", height=0, scrolling=False)

_sp_dashboard, _sp_insights, _sp_affordability, _sp_risk = st.tabs([
    "🏘️ Properties", "🧠 AI Insights", "🏡 Affordability", "📊 Risk & Investment"
])
# Select the requested tab once on entry; preserve native tab state thereafter.
_sp_target = st.session_state.pop("_sp_initial_tab", None)
if _sp_target is not None:
    st.components.v1.html("""
    <script>
    (function(){
      try {
        const w=window.parent, d=w.document;
        let tries=0;
        function selectPage(){
          const tabs=d.querySelectorAll('[role="tab"]');
          const names=['Properties','AI Insights','Affordability','Risk & Investment'];
          const tab=Array.from(tabs).find(t=>t.textContent.includes(names[NUM]));
          if(tab){ if(tab.getAttribute('aria-selected')!=='true') tab.click(); return; }
          if(++tries<60) w.setTimeout(selectPage,100);
        }
        selectPage();
      } catch(e) {}
    })();
    </script>
    """.replace("NUM", str(_sp_target)), height=0, scrolling=False)
with _sp_dashboard:
    st.components.v1.html(_sp_hero_html, height=690, scrolling=False)
    # Dashboard heading
    st.markdown("## Property Dashboard")

    if _selected_is_international:
        st.warning("International listing analytics require currency-aware market data and are not calculated by the INR dashboard.")
        st.info(
            "Selected international listing: "
            + str(_selected_listing_display.get("title") or "Property listing")
            + " · "
            + str(_selected_listing_display.get("_display_price") or "Price not supplied")
            + " · "
            + str(_selected_listing_display.get("_display_location") or _selected_listing_display.get("city") or "")
        )
    else:
        st.caption("Search live properties below. The first API result will automatically power the dashboard; you can choose another listing from its property card.")

    st.caption(
        "Your intelligent real estate dashboard powered by "
        "machine learning and property data analytics."
    )

    # INDIA-ONLY LIVE PROPERTY SEARCH
    st.divider()
    st.markdown('<div id="live-properties"></div>', unsafe_allow_html=True)
    st.markdown("## 🇮🇳 Explore Properties Across India")
    st.caption("Search Indian property listings by city, locality, district or state. This platform is focused exclusively on India.")
    live_country = "India"
    is_india_search = True

    # Reset old international currency values once during migration.
    if st.session_state.get("_india_only_search_version") != "v2":
        st.session_state["global_search_min_budget"] = 0
        st.session_state["global_search_max_budget"] = 0
        st.session_state["_india_only_search_version"] = "v2"

    with st.container(border=True):
        voice_search_event = _smartproperty_voice(
            mode="search",
            key="smartproperty_voice_search_v2",
            assistant_answer=st.session_state.get("voice_assistant_answer", ""),
            selected_pack=st.session_state.get("active_voice_pack", "luxury_agent"),
            default=None,
            height=310
        )

        # Equip events are independent from searches, just like selecting a game voice pack.
        if (isinstance(voice_search_event, dict)
                and voice_search_event.get("type") == "voice_pack_equipped"):
            _pack_event_id = str(voice_search_event.get("event_id") or "")
            if _pack_event_id and _pack_event_id != st.session_state.get("_voice_pack_event_id"):
                _allowed_packs = {"bollywood", "comedy", "cricket", "luxury_agent", "royal_judge"}
                _new_pack = str(voice_search_event.get("personality") or "luxury_agent")
                if _new_pack in _allowed_packs:
                    st.session_state["active_voice_pack"] = _new_pack
                    st.session_state["_voice_pack_event_id"] = _pack_event_id
                    st.session_state["_voice_pack_notice"] = _new_pack.replace("_", " ").title()
                    st.rerun()
        if isinstance(voice_search_event, dict) and voice_search_event.get("type", "voice_search") == "voice_search":
            event_id = str(voice_search_event.get("event_id") or "")
            if event_id and event_id != st.session_state.get("_voice_search_event_id"):
                st.session_state["_voice_search_event_id"] = event_id
                transcript = str(voice_search_event.get("transcript") or "").strip()
                _browser_parsed = voice_search_event.get("parsed")
                parsed_voice = _browser_parsed if isinstance(_browser_parsed, dict) else _parse_voice_property_search(transcript)
                # Validate browser-provided fields before applying them to Streamlit state.
                if isinstance(parsed_voice, dict):
                    _clean_parsed = {}
                    _city_value = str(parsed_voice.get("city") or "").strip()
                    if _city_value and len(_city_value) <= 90:
                        _clean_parsed["city"] = normalize_squareyards_location(_city_value)
                    for _budget_key in ("min_budget", "max_budget"):
                        _budget_value = parsed_voice.get(_budget_key)
                        if _budget_value is not None:
                            try:
                                _budget_value = int(float(_budget_value))
                                if 0 <= _budget_value <= 100000:
                                    _clean_parsed[_budget_key] = _budget_value
                            except (TypeError, ValueError):
                                pass
                    _bedroom_value = str(parsed_voice.get("bedrooms") or "").strip()
                    if _bedroom_value in {"1", "2", "3", "4", "5"}:
                        _clean_parsed["bedrooms"] = _bedroom_value
                    _transaction_value = str(parsed_voice.get("transaction") or "").strip()
                    if _transaction_value in {"For sale", "For rent"}:
                        _clean_parsed["transaction"] = _transaction_value
                    parsed_voice = _clean_parsed
                if parsed_voice.get("city"):
                    st.session_state["global_search_location"] = parsed_voice["city"]
                if parsed_voice.get("bedrooms"):
                    st.session_state["global_search_bedrooms"] = parsed_voice["bedrooms"]
                if parsed_voice.get("transaction"):
                    st.session_state["global_search_transaction"] = parsed_voice["transaction"]
                if parsed_voice.get("min_budget") is not None:
                    st.session_state["global_search_min_budget"] = max(0, parsed_voice["min_budget"])
                if parsed_voice.get("max_budget") is not None:
                    st.session_state["global_search_max_budget"] = max(0, parsed_voice["max_budget"])
                if parsed_voice.get("city"):
                    _voice_city = parsed_voice["city"]
                    _voice_budget = parsed_voice.get("max_budget")
                    _search_language = str(voice_search_event.get("language") or "en-IN")
                    if _voice_budget is not None:
                        _voice_budget_text = f"₹{int(_voice_budget)} लाख के बजट में" if _search_language == "hi-IN" else (f"₹{int(_voice_budget)} लाखांपर्यंत" if _search_language == "mr-IN" else f"a budget of around {int(_voice_budget)} lakh rupees")
                    else:
                        _voice_budget_text = "आपके बताए बजट में" if _search_language == "hi-IN" else ("तुमच्या सांगितलेल्या बजेटमध्ये" if _search_language == "mr-IN" else "your requested budget")
                    _personality = str(voice_search_event.get("personality") or "luxury_agent")
                    _voice_reply = _dynamic_voice_dialogue(
                        _personality, _search_language, "search",
                        location=_voice_city, budget=_voice_budget_text
                    )
                    st.session_state["_voice_search_notice"] = _voice_reply
                    # Run the actual property search on the next Streamlit pass.
                    st.session_state["_voice_auto_search"] = True
                    _requested_gender = str(voice_search_event.get("gender") or "auto")
                    _search_voice, _search_gender = _resolve_voice_pack(
                        _search_language, _requested_gender, _personality
                    )
                    st.session_state["_voice_search_voice_name"] = _search_voice
                    st.session_state["_voice_search_personality"] = _personality
                    st.session_state["_voice_search_language"] = _search_language
                    # Speak once, after the matching property results are ready.
                    st.session_state["_voice_search_gender"] = _search_gender
                else:
                    _voice_reply = (
                        "I heard your request, but I couldn't identify the city. "
                        "Please say the Indian city or locality, and I'll search for you."
                    )
                    _search_language = str(voice_search_event.get("language") or "en-IN")
                    _voice_reply = _voice_personality_text(_voice_reply, voice_search_event.get("personality"), _search_language)
                    st.session_state["_voice_search_notice"] = _voice_reply
                    _gender_requested = str(voice_search_event.get("gender") or "auto")
                    _voice_name, _gender = _resolve_voice_pack(
                        _search_language, _gender_requested,
                        voice_search_event.get("personality", "luxury_agent")
                    )
                    try:
                        _clarification_audio = _make_natural_voice_audio(
                            _voice_reply, _voice_name,
                            voice_search_event.get("personality", "luxury_agent")
                        )
                        _play_voice_audio(
                            _clarification_audio, _voice_reply, _search_language,
                            _gender, voice_search_event.get("personality", "luxury_agent")
                        )
                    except Exception as _voice_error:
                        st.warning(
                            "Voice service is temporarily unavailable after automatic retries. "
                            f"Please try again. Details: {str(_voice_error)[:220]}"
                        )
                st.rerun()

        # Conversational follow-ups live beside the main property search.
        if (isinstance(voice_search_event, dict)
                and voice_search_event.get("type") == "assistant_question"
                and str(voice_search_event.get("event_id") or "") != st.session_state.get("_voice_assistant_event_id")):
            _question = str(voice_search_event.get("question") or "").strip()
            _lang = str(voice_search_event.get("language") or "en-IN")
            _style = str(voice_search_event.get("personality") or "luxury_agent")
            if _question:
                _q = _question.casefold()
                if any(term in _q for term in ("cheaper", "less expensive", "lower budget", "reduce budget", "सस्ता", "कम बजट", "स्वस्त", "कमी बजेट")):
                    _current_cap = int(st.session_state.get("global_search_max_budget", 200) or 200)
                    st.session_state["global_search_max_budget"] = max(1, int(_current_cap * 0.85))
                    st.session_state["_voice_auto_search"] = True
                    _answer = f"Got it. I’ve tightened the maximum budget to about ₹{st.session_state['global_search_max_budget']} lakh. Let’s see more affordable options."
                elif any(term in _q for term in ("navi mumbai", "navimumbai")):
                    st.session_state["global_search_location"] = "Navi Mumbai"
                    st.session_state["_voice_auto_search"] = True
                    _answer = "Switching the search to Navi Mumbai. Let’s check the available options there."
                else:
                    _answer = _build_voice_assistant_answer(_question)
                _answer = _voice_personality_text(_answer, _style, _lang)
                st.session_state["voice_assistant_answer"] = _answer
                st.session_state["_voice_search_notice"] = _answer
                _gender_requested = str(voice_search_event.get("gender") or "auto")
                _voice_name, _gender = _resolve_voice_pack(_lang, _gender_requested, _style)
                st.session_state["_voice_search_gender"] = _gender
                st.session_state["_voice_search_language"] = _lang
                st.session_state["_voice_search_personality"] = _style
                try:
                    st.session_state["voice_natural_audio"] = _make_natural_voice_audio(_answer, _voice_name, _style)
                    st.session_state["voice_natural_audio_label"] = "SmartProperty AI — " + _style.replace("_", " ").title()
                    st.session_state["voice_natural_audio_autoplay"] = True
                except Exception as _err:
                    st.session_state["voice_natural_audio_error"] = str(_err)[:220]
                st.session_state["_voice_assistant_event_id"] = str(voice_search_event.get("event_id") or "")
                st.rerun()

        # Automatically play a follow-up response without showing an audio player.
        if st.session_state.get("voice_natural_audio"):
            _queued_audio = st.session_state.pop("voice_natural_audio")
            _queued_text = st.session_state.pop("voice_assistant_answer", "")
            _queued_lang = st.session_state.get("_voice_search_language", "en-IN")
            _queued_gender = st.session_state.get("_voice_search_gender", "female")
            _queued_style = st.session_state.get("_voice_search_personality", "luxury_agent")
            _play_voice_audio(
                _queued_audio, _queued_text, _queued_lang,
                _queued_gender, _queued_style
            )
            st.session_state.pop("voice_natural_audio_label", None)
            st.session_state.pop("voice_natural_audio_autoplay", None)
        if st.session_state.get("voice_natural_audio_error"):
            st.caption("Voice response could not be prepared after automatic retries. Please try again in a moment.")
            st.session_state.pop("voice_natural_audio_error", None)

        search_col1, search_col2 = st.columns([1.5, 1])
        with search_col1:
            live_city = st.text_input(
                "Indian city, locality, district or state",
                value="",
                placeholder="e.g. Mumbai, Pune, Thane, Panvel, Maharashtra",
                key="global_search_location"
            ).strip()
        with search_col2:
            live_search_type = st.selectbox(
                "Listing purpose", ["For sale", "For rent"],
                key="global_search_transaction"
            )

        filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
        currency_label = "₹ lakh"
        default_max_budget = 0
        st.caption("Enter budgets in ₹ lakh (50 = ₹50 lakh; 100 = ₹1 crore). Set Maximum budget to 0 for no upper price limit. Choose Bedrooms = Any to broaden your search.")
        with filter_col1:
            live_min_budget = st.number_input("Minimum budget (₹ lakh)", min_value=0, value=0, step=5, key="global_search_min_budget")
        with filter_col2:
            live_max_budget = st.number_input("Maximum budget (₹ lakh)", min_value=0, value=default_max_budget, step=5, key="global_search_max_budget")
        with filter_col3:
            live_bhk = st.selectbox("Bedrooms", ["Any", "1", "2", "3", "4", "5"], key="global_search_bedrooms")
        with filter_col4:
            live_result_count = st.selectbox("Results to show", [5, 10, 20, 30, 50], index=1, key="global_search_result_count")
        _voice_triggered_search = st.session_state.pop("_voice_auto_search", False)
        run_live_search = st.button(
            "🔎 Search Properties",
            type="primary",
            use_container_width=True,
            key="run_unified_property_search"
        ) or _voice_triggered_search

        if run_live_search:
            if not live_city:
                st.warning("Enter a city, locality, state or region before searching.")
            elif live_max_budget and live_min_budget > live_max_budget:
                st.warning("Minimum budget cannot be greater than maximum budget.")
            else:
                try:
                    # India-only provider: resolve the exact place first, then search listings.
                    normalized_city, exact_location_scope, display_location = _squareyards_resolve_location(live_city)
                    min_price = int(live_min_budget * 100000) if live_min_budget else None
                    max_price = int(live_max_budget * 100000) if live_max_budget else None
                    bhk_value = live_bhk if live_bhk != "Any" else None
                    tool_name = "search_properties"
                    args = {
                        "listingType": "Sale" if live_search_type == "For sale" else "Rent",
                        "page": 1,
                        "size": int(live_result_count),
                    }
                    if exact_location_scope:
                        # Square Yards documents these forProperties IDs as the precise
                        # alternative to a fuzzy free-text location lookup.
                        args.update(exact_location_scope)
                    else:
                        args["location"] = normalized_city
                    if bhk_value:
                        args["bedrooms"] = f"{bhk_value} BHK"
                    if min_price is not None:
                        args["minPrice"] = min_price
                    if max_price is not None:
                        args["maxPrice"] = max_price
                    args = {key: value for key, value in args.items() if value is not None}

                    # Animated liquid-glass loader. The HTML component runs its own
                    # lightweight CSS/JS animation while the provider request is in flight.
                    # It makes no network calls and is shared by typed + voice searches.
                    # Use native Streamlit Markdown rather than an iframe component.
                    # Components are mounted after the Python run yields, so a blocking
                    # API call can finish before the iframe ever becomes visible.
                    # Native Markdown deltas render immediately and stay in place while
                    # the synchronous provider request is running.
                    search_loader = st.empty()
                    search_loader.markdown(
                        """
                    <style>
                    @keyframes sp-house-bob { 0%,100%{transform:translateY(1px) rotate(-2deg)} 50%{transform:translateY(-8px) rotate(2deg)} }
                    @keyframes sp-orbit-turn { to{transform:rotate(360deg)} }
                    @keyframes sp-glass-shine { 0%,15%{transform:translateX(-130%)} 70%,100%{transform:translateX(130%)} }
                    @keyframes sp-dot-pulse { 0%,100%{opacity:.45;transform:scale(.82)} 50%{opacity:1;transform:scale(1.15)} }
                    @keyframes sp-msg-cycle { 0%,18%{opacity:1} 22%,100%{opacity:0} }
                    .sp-live-loader{position:relative;display:flex;align-items:center;gap:20px;min-height:150px;padding:17px 22px;overflow:hidden;border:1px solid rgba(255,255,255,.9);border-radius:25px;background:linear-gradient(135deg,rgba(255,255,255,.68),rgba(224,238,253,.34) 55%,rgba(255,255,255,.45));box-shadow:0 15px 38px rgba(35,66,105,.12),inset 0 1px 1px rgba(255,255,255,.98);backdrop-filter:blur(25px) saturate(175%);-webkit-backdrop-filter:blur(25px) saturate(175%);color:#203b5b}
                    .sp-live-loader:before{content:'';position:absolute;inset:0;pointer-events:none;background:linear-gradient(110deg,transparent 20%,rgba(255,255,255,.52) 48%,transparent 68%);transform:translateX(-130%);animation:sp-glass-shine 3.6s ease-in-out infinite}
                    .sp-live-scene{position:relative;flex:0 0 112px;width:112px;height:112px;display:grid;place-items:center}
                    .sp-live-orbit{position:absolute;width:96px;height:43px;border:1.5px solid rgba(89,143,199,.6);border-radius:50%;box-shadow:0 0 13px rgba(113,171,225,.2);animation:sp-orbit-turn 5s linear infinite}
                    .sp-live-orbit.two{transform:rotate(60deg);border-color:rgba(255,255,255,.95);animation-direction:reverse}
                    .sp-live-home{position:relative;z-index:2;font-size:54px;filter:drop-shadow(0 8px 8px rgba(52,91,139,.2));animation:sp-house-bob 2.1s ease-in-out infinite}
                    .sp-live-key{position:absolute;right:4px;top:15px;font-size:20px;animation:sp-house-bob 1.7s ease-in-out infinite reverse}
                    .sp-live-copy{position:relative;z-index:1;flex:1;min-width:0}
                    .sp-live-kicker{color:#6684a4;font-size:9px;font-weight:800;letter-spacing:.17em}
                    .sp-live-title{margin-top:4px;color:#203b5b;font-size:18px;font-weight:800;letter-spacing:-.035em}
                    .sp-live-msgs{position:relative;min-height:21px;margin-top:6px;color:#617992;font-size:12px;font-weight:550}
                    .sp-live-msgs span{position:absolute;left:0;top:0;opacity:0;animation:sp-msg-cycle 12s infinite}
                    .sp-live-msgs span:nth-child(1){animation-delay:0s}.sp-live-msgs span:nth-child(2){animation-delay:2.4s}.sp-live-msgs span:nth-child(3){animation-delay:4.8s}.sp-live-msgs span:nth-child(4){animation-delay:7.2s}.sp-live-msgs span:nth-child(5){animation-delay:9.6s}
                    .sp-live-track{height:5px;margin-top:11px;overflow:hidden;border-radius:99px;background:rgba(99,145,190,.17)}
                    .sp-live-track:after{content:'';display:block;width:32%;height:100%;border-radius:99px;background:linear-gradient(90deg,#91b9df,#5f91c2,#dceeff);box-shadow:0 0 10px rgba(96,151,207,.4);animation:sp-glass-shine 2.1s ease-in-out infinite}
                    .sp-live-foot{display:flex;align-items:center;gap:7px;margin-top:9px;color:#8294a8;font-size:10px}
                    .sp-live-dot{width:6px;height:6px;border-radius:50%;background:#72ae8c;box-shadow:0 0 0 4px rgba(114,174,140,.13);animation:sp-dot-pulse 1.4s ease-in-out infinite}
                    @media(max-width:520px){.sp-live-loader{gap:8px;padding:12px;min-height:126px}.sp-live-scene{flex-basis:82px;width:82px;height:90px}.sp-live-home{font-size:43px}.sp-live-orbit{width:76px}.sp-live-title{font-size:15px}.sp-live-msgs{font-size:10px}}
                    @media(prefers-reduced-motion:reduce){.sp-live-loader *,.sp-live-loader:before{animation-duration:8s!important}}
                    </style>
                    <div class="sp-live-loader" role="status" aria-live="polite">
                      <div class="sp-live-scene"><div class="sp-live-orbit"></div><div class="sp-live-orbit two"></div><div class="sp-live-home">🏡</div><div class="sp-live-key">🔑</div></div>
                      <div class="sp-live-copy">
                        <div class="sp-live-kicker">SMARTPROPERTY AI · LIVE SEARCH</div>
                        <div class="sp-live-title">The house hunt is on…</div>
                        <div class="sp-live-msgs">
                          <span>Checking homes… hopefully one has a perfect balcony.</span>
                          <span>House-hunting mode ON. Sofa-testing mode soon. 🛋️</span>
                          <span>Looking for your dream home. Our tiny house is doing cardio.</span>
                          <span>Checking listings… no, we cannot keep the swimming pool. 😄</span>
                          <span>Almost there. The keys are playing hide-and-seek. 🔑</span>
                        </div>
                        <div class="sp-live-track"></div>
                        <div class="sp-live-foot"><i class="sp-live-dot"></i> Searching listings for your location</div>
                      </div>
                    </div>
                    """,
                        unsafe_allow_html=True
                    )
                    try:
                        live_payload = squareyards_search(tool_name, json.dumps(args, sort_keys=True))
                    finally:
                        search_loader.empty()
                    live_rows = _extract_squareyards_rows(live_payload, ["listings", "results"])
                    provider_name = "Square Yards"
                    currency_code = "INR"
                    # When the provider had no exact entity ID, verify its free-text
                    # results before showing them. This prevents a nearby city being
                    # presented as if it were the requested location.
                    if live_rows and not exact_location_scope:
                        matching_rows = [
                            row for row in live_rows
                            if isinstance(row, dict) and _listing_matches_requested_location(row, normalized_city)
                        ]
                        rejected_nearby_rows = len(live_rows) - len(matching_rows)
                        live_rows = matching_rows
                    else:
                        rejected_nearby_rows = 0
                    if live_rows:
                        # Remove duplicate listing records before rendering cards.
                        unique_rows = []
                        seen_listing_keys = set()
                        for candidate in live_rows:
                            if not isinstance(candidate, dict):
                                continue
                            candidate_id = _first_value(candidate, "id", "listing_id", "listingId", "propertyId", "propertyid")
                            candidate_title = str(_first_value(candidate, "title", "name") or "").strip().casefold()
                            candidate_place = str(_first_value(candidate, "address", "locality", "location", "city") or "").strip().casefold()
                            dedupe_key = (str(candidate_id).strip() if candidate_id else f"{candidate_title}|{candidate_place}")
                            if dedupe_key and dedupe_key not in seen_listing_keys:
                                seen_listing_keys.add(dedupe_key)
                                unique_rows.append(candidate)
                        live_rows = unique_rows
                        # The live API response becomes the single source for the dashboard,
                        # charts and comparable listings. CSV remains only the ML training reference.
                        st.session_state["live_api_results"] = live_rows
                        st.session_state["live_api_search_meta"] = {
                            "location": display_location,
                            "transaction": live_search_type,
                            "provider": provider_name,
                            "country": live_country,
                        }
                        if live_rows:
                            _first_live = dict(live_rows[0])
                            _first_live["_provider"] = provider_name
                            _first_live["_country_code"] = currency_code
                            _first_live["_country_name"] = live_country
                            _first_live["_is_international"] = False
                            _first_live.setdefault("city", _first_live.get("city") or _first_live.get("locality") or display_location)
                            _first_live.setdefault("listingType", "Rent" if live_search_type == "For rent" else "Sale")
                            st.session_state["selected_live_property"] = _first_live
                            _first_norm = _normalise_live_listing(_first_live, display_location)
                            if _first_norm.get("price_lakh") is not None:
                                st.session_state["new_property_price"] = max(1.0, float(_first_norm["price_lakh"]))
                            if _first_norm.get("monthly_rent") is not None:
                                st.session_state["new_monthly_rent"] = max(0, int(_first_norm["monthly_rent"]))
                        else:
                            st.session_state.pop("selected_live_property", None)
                        st.session_state["voice_last_results"] = [
                            {
                                "title": str(_first_value(item, "title", "name") or "Property listing"),
                                "place": str(_first_value(item, "address", "locality", "city") or display_location),
                                "price": str(_first_value(item, "priceText", "price") or "Price not supplied"),
                                "bedrooms": str(_first_value(item, "bhk", "bedrooms") or "Not supplied"),
                            }
                            for item in live_rows[:10] if isinstance(item, dict)
                        ]
                        seen_photo_urls = set()
                        st.success(
                            f"Found {len(live_rows)} unique {live_search_type.lower()} result(s) "
                            f"for {display_location}. Showing up to {len(live_rows)}."
                        )
                        if _voice_triggered_search:
                            _result_language = st.session_state.get("_voice_search_language", "en-IN")
                            _result_pack = st.session_state.get("_voice_search_personality", "luxury_agent")
                            _results_reply = _dynamic_voice_dialogue(
                                _result_pack, _result_language, "found",
                                location=display_location, count=len(live_rows)
                            )
                            _spoken_listings = st.session_state.get("voice_last_results", [])[:2]
                            _spoken_details = " ".join(
                                f"{item.get('title', 'Property listing')}, "
                                f"{item.get('place', display_location)}, "
                                f"{item.get('price', 'price not supplied')}."
                                for item in _spoken_listings
                            )
                            if _spoken_details:
                                _results_reply += " " + _spoken_details
                            try:
                                _results_audio = _make_natural_voice_audio(
                                    _results_reply,
                                    st.session_state.get("_voice_search_voice_name", "en-IN-NeerjaNeural"),
                                    st.session_state.get("_voice_search_personality", "luxury_agent")
                                )
                                _play_voice_audio(
                                    _results_audio, _results_reply, _result_language,
                                    st.session_state.get("_voice_search_gender", "female"),
                                    st.session_state.get("_voice_search_personality", "luxury_agent")
                                )
                            except Exception as _voice_error:
                                st.warning(
                                    "Voice service is temporarily unavailable after automatic retries. "
                                    f"Your property results are ready; please try voice again. Details: {str(_voice_error)[:220]}"
                                )
                        for row_start in range(0, len(live_rows), 2):
                            card_cols = st.columns(2)
                            for card_col, item in zip(card_cols, live_rows[row_start:row_start + 2]):
                                if not isinstance(item, dict):
                                    continue
                                with card_col:
                                    if is_india_search:
                                        title = _first_value(item, "title", "name") or "Property listing"
                                        place = ", ".join(str(x) for x in [
                                            item.get("locality"), item.get("city")
                                        ] if x)
                                        price_value = _first_value(item, "priceText", "price")
                                        if isinstance(price_value, (int, float)):
                                            price_display = f"₹{price_value:,.0f}"
                                        else:
                                            price_display = str(price_value) if price_value is not None else "Price not supplied"
                                        area_value = _first_value(item, "areaSqft", "areaText", "area")
                                        bedrooms_value = _first_value(item, "bhk", "bedrooms")
                                        image_candidates = _listing_image_urls(item)
                                        # Keep the first results render fast: do not make a
                                        # second network request for every listing just to find a photo.
                                        # The listing's own image URL is used when supplied.
                                        listing_url = _first_value(item, "url", "link", "propertyUrl", "detailUrl")
                                        map_location = _first_value(item, "address", "locality", "location") or place or display_location
                                        map_country = "India"
                                    else:
                                        title = _first_value(item, "title", "name") or "International property listing"
                                        place = ", ".join(str(x) for x in [
                                            item.get("address"), item.get("city"), item.get("countryName") or item.get("country")
                                        ] if x)
                                        usd_price = _first_value(item, "price_usd", "priceUsd")
                                        original_price = _first_value(item, "original_price", "originalPrice")
                                        original_currency = _first_value(item, "original_currency", "originalCurrency")
                                        if original_price is not None and original_currency:
                                            price_display = f"{original_currency} {original_price:,.0f}" if isinstance(original_price, (int, float)) else f"{original_currency} {original_price}"
                                        elif usd_price is not None:
                                            price_display = f"US$ {float(usd_price):,.0f}"
                                        else:
                                            price_display = "Price not supplied"
                                        area_value = _first_value(item, "area_sqm", "areaSqm", "size_sqm", "area")
                                        bedrooms_value = _first_value(item, "bedrooms", "beds")
                                        image_candidates = _listing_image_urls(item)

                                        # Do not call the detail endpoint per card during the
                                        # initial search render; it serializes network waits.
                                        listing_url = _first_value(item, "url", "listing_url", "source_url", "sourceUrl", "listingUrl")
                                        map_location = _first_value(item, "address", "location", "city") or display_location
                                        map_country = live_country
                                        if area_value is not None:
                                            try:
                                                area_value = f"{float(area_value):,.0f} m²"
                                            except (TypeError, ValueError):
                                                area_value = str(area_value)

                                    # FAST IMAGE RENDERING:
                                    # Use provider image URLs directly in the browser instead of
                                    # downloading bytes and searching external photo indexes in
                                    # Python for every card. Those serial requests delayed results.
                                    image_url = next(
                                        (
                                            candidate for candidate in image_candidates[:3]
                                            if isinstance(candidate, str)
                                            and candidate.startswith(("https://", "http://"))
                                            and candidate not in seen_photo_urls
                                        ),
                                        None
                                    )
                                    if image_url:
                                        seen_photo_urls.add(image_url)
                                        st.image(image_url, use_container_width=True)
                                        st.caption(f"Listing image supplied by {provider_name}")
                                    else:
                                        st.markdown(
                                            "<div style='height:170px;display:flex;align-items:center;justify-content:center;"
                                            "border:1px dashed rgba(90,120,160,.45);border-radius:18px;"
                                            "background:rgba(255,255,255,.12);color:#9aa8b8;text-align:center;padding:18px;'>"
                                            "<div><div style='font-size:30px;'>🏡</div>"
                                            "<b>Property photo unavailable</b></div></div>",
                                            unsafe_allow_html=True
                                        )

                                    st.markdown(f"**{title}**")
                                    if place:
                                        st.caption(f"📍 {place}")
                                    st.markdown(f"### {price_display}")

                                    detail_parts = []
                                    if bedrooms_value:
                                        detail_parts.append(f"{bedrooms_value} bedrooms")
                                    if area_value:
                                        detail_parts.append(str(area_value))
                                    prop_type = _first_value(item, "type", "property_type", "propertyType")
                                    if prop_type:
                                        detail_parts.append(str(prop_type))
                                    if detail_parts:
                                        st.write(" · ".join(detail_parts))

                                    if is_india_search and item.get("isVerified") is True:
                                        st.caption("✓ Square Yards verified listing")

                                    map_query = urllib.parse.quote(f"{title}, {map_location}, {map_country}")
                                    st.link_button(
                                        "🗺️ View this property on Google Maps",
                                        f"https://www.google.com/maps/search/?api=1&query={map_query}",
                                        use_container_width=True
                                    )
                                    if listing_url and str(listing_url).startswith(("https://", "http://")):
                                        st.link_button("View original listing", str(listing_url), use_container_width=True)

                                    # Each card needs its own stable key. Some provider
                                    # records omit an ID, so fall back to row index + title.
                                    listing_id = _first_value(
                                        item, "id", "listing_id", "listingId", "propertyId", "propertyid"
                                    )
                                    listing_key = str(
                                        listing_id if listing_id not in (None, "")
                                        else f"{row_start}_{str(title)[:30]}"
                                    )
                                    if st.button(
                                        "Use this listing for AI dashboard",
                                        key=f"use_global_listing_{provider_name}_{listing_key}",
                                        use_container_width=True
                                    ):
                                        selected_live = dict(item)
                                        selected_live["_provider"] = provider_name
                                        selected_live["_country_code"] = currency_code
                                        selected_live["_country_name"] = live_country
                                        selected_live["_is_international"] = not is_india_search
                                        selected_live.setdefault("city", item.get("city") or display_location)
                                        selected_live.setdefault(
                                            "listingType",
                                            "Rent" if live_search_type == "For rent" else "Sale"
                                        )
                                        if not is_india_search:
                                            selected_live["_display_price"] = price_display
                                            selected_live["_display_location"] = display_location
                                        st.session_state["selected_live_property"] = selected_live
                                        _chosen_norm = _normalise_live_listing(selected_live, display_location)
                                        if _chosen_norm.get("price_lakh") is not None:
                                            st.session_state["new_property_price"] = max(1.0, float(_chosen_norm["price_lakh"]))
                                        if _chosen_norm.get("monthly_rent") is not None:
                                            st.session_state["new_monthly_rent"] = max(0, int(_chosen_norm["monthly_rent"]))
                                        st.rerun()
                                    st.divider()
                    else:
                        if rejected_nearby_rows:
                            st.warning(
                                f"Square Yards returned {rejected_nearby_rows} result(s) for a different or nearby location, "
                                f"not an exact match for {display_location}. Those results were hidden. "
                                "Try the exact city/locality name (for Ladakh, try Leh if that is the intended area). "
                                "If the exact place still has no listings, the provider may not currently cover it."
                            )
                        else:
                            st.info(
                                f"No exact property listings were returned for {display_location}. "
                                "This app searches across India, but available results depend on Square Yards' location and listing coverage."
                            )
                        if _voice_triggered_search:
                            _result_language = st.session_state.get("_voice_search_language", "en-IN")
                            _result_pack = st.session_state.get("_voice_search_personality", "luxury_agent")
                            _no_results_reply = _dynamic_voice_dialogue(
                                _result_pack, _result_language, "empty",
                                location=display_location
                            )
                            try:
                                _no_results_audio = _make_natural_voice_audio(
                                    _no_results_reply,
                                    st.session_state.get("_voice_search_voice_name", "en-IN-NeerjaNeural"),
                                    st.session_state.get("_voice_search_personality", "luxury_agent")
                                )
                                _play_voice_audio(
                                    _no_results_audio, _no_results_reply,
                                    _result_language,
                                    st.session_state.get("_voice_search_gender", "female"),
                                    st.session_state.get("_voice_search_personality", "luxury_agent")
                                )
                            except Exception as _voice_error:
                                st.warning(
                                    "Voice service is temporarily unavailable after automatic retries. "
                                    f"Your property results are ready; please try voice again. Details: {str(_voice_error)[:220]}"
                                )
                        api_message = (
                            live_payload.get("message") or live_payload.get("note")
                            if isinstance(live_payload, dict) else None
                        )
                        # Square Yards may return a location-resolution note even
                        # when no listings match. Show it as context, not as an error
                        # or as if it were a property-search result.
                        if rejected_nearby_rows:
                            st.caption("Nearby-city results were intentionally excluded to keep the search location accurate.")
                        elif is_india_search and isinstance(api_message, str) and api_message.strip().lower().startswith("resolved "):
                            st.caption(f"Location recognized by Square Yards: {normalized_city}.")
                            st.info(
                                "The location was recognized, but no listings matched the current filters. "
                                "Try Bedrooms = Any or remove the budget limit."
                            )
                        else:
                            st.info(api_message or "No listings matched this exact location. Try another name for the same area or remove filters.")
                except ImportError:
                    st.error(
                        "The Square Yards MCP package is missing. Install the project's "
                        "requirements.txt dependencies and redeploy."
                    )
                except Exception as error:
                    st.error(f"Property search could not be completed: {error}")
                    st.caption("Check the country, location and API key settings, then try again.")

        if not is_india_search:
            st.markdown(
                '<div style="font-size:12px;color:#60748d;margin-top:8px;">'
                'Powered by '
                '<a href="https://untera.io" target="_blank">Untera</a>'
                '</div>',
                unsafe_allow_html=True
            )

    st.caption(
        "Data note: Square Yards listings are informational and may not reflect "
        "current availability or final transaction prices. Verify details with the listing provider. "
        "The AI estimate uses a sample-data model and is not a live market valuation. "
        "Only unique photo URLs supplied by the listing provider are displayed. Missing or repeated photos are shown as unavailable, never replaced with stock images."
    )

    # ==========================================
    # LIVE API -> SINGLE DASHBOARD DATA SOURCE
    # ==========================================

    _dashboard_meta = st.session_state.get("live_api_search_meta", {})
    _dashboard_raw_rows = st.session_state.get("live_api_results", [])
    _dashboard_selected = st.session_state.get("selected_live_property", {})
    _dashboard_live_mode = isinstance(_dashboard_selected, dict) and bool(_dashboard_selected)

    _live_dashboard_records = [
        _normalise_live_listing(row, _dashboard_meta.get("location", location))
        for row in _dashboard_raw_rows if isinstance(row, dict)
    ]
    live_dashboard_df = pd.DataFrame(_live_dashboard_records)
    if not live_dashboard_df.empty:
        live_dashboard_df = live_dashboard_df.drop_duplicates(
            subset=["property_name", "location", "price_display"], keep="first"
        ).reset_index(drop=True)

    _live_rent_available = False
    _is_rental_listing = False
    if _dashboard_live_mode:
        _selected_live = _dashboard_selected
        _selected_listing_display = dict(_dashboard_selected)
        _selected_is_international = False
        _selected_norm = _normalise_live_listing(_dashboard_selected, _dashboard_meta.get("location", ""))
        location = str(_selected_norm.get("city") or _dashboard_meta.get("location") or location)
        property_type = str(_selected_norm.get("property_type") or "Property")
        _is_rental_listing = _selected_norm.get("listing_type") == "For rent"
        price_lakh = float(_selected_norm["price_lakh"] or 0) if not _is_rental_listing else 0.0
        area = int(_selected_norm["area_sqft"] or 0) if _selected_norm.get("area_sqft") else 0
        age = int(_selected_norm["building_age"] or 0) if _selected_norm.get("building_age") else 0
        monthly_rent = int(_selected_norm["monthly_rent"] or 0) if _selected_norm.get("monthly_rent") is not None else 0
        _live_rent_available = _selected_norm.get("monthly_rent") is not None
        price_rupees = price_lakh * 100000
        price_per_sqft = price_rupees / area if price_rupees > 0 and area > 0 else 0
        annual_rent = monthly_rent * 12
        gross_yield = (annual_rent / price_rupees * 100) if price_rupees > 0 and _live_rent_available else 0
        if not _is_rental_listing and price_lakh > 0 and area > 0:
            input_data = pd.DataFrame([{
                "city": location, "property_type": property_type,
                "area_sqft": area, "building_age": age
            }])
            predicted_lakh = max(0, float(model.predict(input_data)[0]))
        else:
            predicted_lakh = 0.0
        difference = price_lakh - predicted_lakh
        difference_percent = difference / predicted_lakh * 100 if predicted_lakh > 0 else 0
        compare_location = True
    else:
        _selected_is_international = False
        _selected_listing_display = {}
        _live_rent_available = False

    # The charts and comparison table use only the current API response after a search.
    # Before the first search, show a clear empty state rather than silently using CSV records.
    _live_comparable_df = live_dashboard_df.copy() if not live_dashboard_df.empty else pd.DataFrame(
        columns=["property_name", "location", "city", "property_type", "price_lakh", "area_sqft", "monthly_rent", "building_age", "bedrooms", "price_per_sqft", "gross_yield", "listing_type", "price_display", "listing_id"]
    )
    if not _live_comparable_df.empty:
        _live_comparable_df["price_per_sqft"] = pd.to_numeric(_live_comparable_df["price_per_sqft"], errors="coerce")
        _live_comparable_df["price_lakh"] = pd.to_numeric(_live_comparable_df["price_lakh"], errors="coerce")
        _live_comparable_df["area_sqft"] = pd.to_numeric(_live_comparable_df["area_sqft"], errors="coerce")
        _live_comparable_df["monthly_rent"] = pd.to_numeric(_live_comparable_df["monthly_rent"], errors="coerce")

    # ==========================================
    # 1. MAIN PROPERTY KPI CARDS
    # ==========================================

    st.markdown("### 📊 Property Overview")
    if _dashboard_live_mode:
        st.caption("Live dashboard · Values are connected to your selected API property and current search results.")
    elif st.session_state.get("live_api_search_meta"):
        st.info("Your current API search did not return a selected listing. Run another search to refresh the live dashboard.")
    else:
        st.info("Search for a live property above. The dashboard will switch from demo data to the API listing automatically.")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "🏠 Asking Price",
        (f"₹{monthly_rent:,.0f} / month" if _is_rental_listing else (f"₹{price_lakh:,.1f} L" if _dashboard_live_mode else f"₹{price_lakh:,.1f} L"))
    )

    m2.metric(
        "🤖 AI Estimated Value",
        f"₹{predicted_lakh:,.1f} L" if predicted_lakh > 0 and not _is_rental_listing else "Not available"
    )

    m3.metric(
        "📐 Price / Sq. Ft.",
        f"₹{price_per_sqft:,.0f}" if price_per_sqft > 0 else "Not supplied"
    )

    m4.metric(
        "💰 Rental Yield",
        f"{gross_yield:.2f}%" if _live_rent_available and gross_yield > 0 else "Not supplied"
    )

    st.divider()


    # CSV-backed featured-property cards removed. The single Explore Properties
    # feature above is the live Square Yards search and is the source for property discovery.

    # ==========================================
    # 3. AI PROPERTY ANALYTICS
    # ==========================================


with _sp_insights:
    st.markdown('<div id="ai-insights"></div>', unsafe_allow_html=True)

    ai_col1, ai_col2 = st.columns(2)

    # AI valuation insight
    with ai_col1:

        st.markdown("#### 📈 AI Price Analysis")

        if predicted_lakh <= 0:
            st.info("AI valuation is unavailable because the selected API listing did not provide enough sale-price and area details.")
        else:
            st.metric("AI Estimated Property Value", f"₹{predicted_lakh:,.2f} L")
            st.write(f"Your live asking price is ₹{price_lakh:,.2f} lakh.")

        if predicted_lakh <= 0:
            pass
        elif difference > 0:

            st.warning(
                f"Your asking price is "
                f"{difference_percent:.1f}% above the "
                "AI estimated value."
            )

        elif difference < 0:

            st.success(
                f"Your asking price is "
                f"{abs(difference_percent):.1f}% below the "
                "AI estimated value."
            )

        else:

            st.info(
                "Your asking price matches the AI estimated value."
            )

    # Investment insights
    with ai_col2:

        st.markdown("#### 💡 Investment Snapshot")

        st.metric("Monthly Rental Income", f"₹{monthly_rent:,.0f}" if _live_rent_available else "Not supplied by provider")
        st.metric("Annual Rental Income", f"₹{annual_rent:,.0f}" if _live_rent_available else "Not supplied by provider")
        st.metric("Gross Rental Yield", f"{gross_yield:.2f}%" if _live_rent_available and gross_yield > 0 else "Not available")
        st.metric("Price per Sq. Ft.", f"₹{price_per_sqft:,.0f}" if price_per_sqft > 0 else "Not supplied")

    st.divider()

    # ==========================================
    # 4. AI RECOMMENDATION
    # ==========================================

    st.markdown("### 🧠 Smart AI Recommendation")

    if predicted_lakh > 0 and not _is_rental_listing:

        if abs(difference_percent) <= 10:

            st.success(
                "The asking price is within 10% of the "
                "machine learning estimate. Compare similar "
                "properties before making a decision."
            )

        elif difference > 0:

            st.warning(
                "The asking price is higher than the AI estimate. "
                "Consider checking comparable properties and "
                "negotiating the price."
            )

        else:

            st.success(
                "The asking price is below the AI estimate. "
                "Check the property's condition, documents and "
                "location before making a decision."
            )

    else:

        st.info(
            "The AI valuation is unavailable for this property."
        )

    st.caption(
        "The Random Forest model is trained on the project's sample CSV, but the selected property's inputs and asking price come from the live API listing. This is an estimate, not a verified market valuation."
    )

    st.divider()
    # Prediction explanation
    st.markdown("## 🤖 AI price analysis")

    left, right = st.columns(2)

    with left:
        st.markdown("### Estimated vs Asking Price")

        comparison_chart = pd.DataFrame({
            "Price Type": ["AI Estimate", "Asking Price"],
            "Price (₹ lakh)": [predicted_lakh, price_lakh]
        })

        fig = px.bar(
            comparison_chart,
            x="Price Type",
            y="Price (₹ lakh)",
            color="Price Type",
            text="Price (₹ lakh)",
            color_discrete_sequence=["#60A5FA", "#A78BFA"]
        )

        fig.update_traces(
            marker_line_width=0,
            texttemplate="₹%{y:.2f} L",
            textposition="outside",
            marker_cornerradius=12
        )

        fig.update_layout(
            paper_bgcolor="rgba(255,255,255,0)",
            plot_bgcolor="rgba(255,255,255,0)",
            font=dict(color="#243B53", size=14),
            showlegend=False,
            height=400,
            margin=dict(l=20, r=20, t=40, b=20),
            yaxis=dict(
                showgrid=True,
                gridcolor="rgba(100,140,200,0.15)",
                zeroline=False
            ),
            xaxis=dict(showgrid=False),
            bargap=0.45
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with right:
        st.markdown("### Assessment")

        if predicted_lakh <= 0:
            st.info("A price assessment is unavailable because the API listing does not contain enough data for the model.")
        elif abs(difference_percent) <= 10:
            st.info(
                "The asking price is within 10% of the model estimate. "
                "Check more comparable properties before deciding."
            )
        elif difference > 0:
            st.warning(
                f"The asking price is {difference_percent:.1f}% above "
                "the model estimate. Investigate the difference."
            )
        else:
            st.success(
                f"The asking price is {abs(difference_percent):.1f}% below "
                "the model estimate. Verify property condition and documents."
            )

        st.write(f"Estimated annual rent: ₹{annual_rent:,.0f}" if _live_rent_available else "Rental data was not supplied by the listing API.")
        st.write(f"Estimated monthly rent: ₹{monthly_rent:,.0f}" if _live_rent_available else "")

        st.caption(
            "Gross yield excludes maintenance, vacancy, taxes and "
            "other ownership costs."
        )

    # Comparable properties from the current live API search (never from the CSV dataset).
    st.markdown("## 🏘️ Comparable live properties")

    comparison = _live_comparable_df.copy()
    if not comparison.empty:
        comparison = comparison[comparison["price_lakh"].notna() & comparison["area_sqft"].notna()]

    if not comparison.empty:
        median_price = comparison["price_per_sqft"].dropna().median()
        if pd.notna(median_price):
            st.metric("Live search median price per sq. ft.", f"₹{median_price:,.0f}")
        display_columns = [c for c in ["property_name", "location", "property_type", "price_lakh", "area_sqft", "monthly_rent", "bedrooms", "price_per_sqft"] if c in comparison.columns]
        st.dataframe(
            comparison[display_columns].rename(columns={
                "property_name": "Property", "location": "Location", "property_type": "Type",
                "price_lakh": "Price (₹ lakh)", "area_sqft": "Area (sq. ft.)",
                "monthly_rent": "Monthly rent (₹)", "bedrooms": "Bedrooms",
                "price_per_sqft": "Price / sq. ft. (₹)"
            }), use_container_width=True, hide_index=True
        )
        st.markdown("### 🏙️ Live Property Price Distribution")
        chart_data = comparison.dropna(subset=["price_lakh"]).copy()
        if not chart_data.empty:
            fig = px.bar(
                chart_data, x="property_name", y="price_lakh", color="price_lakh",
                color_continuous_scale=["#60A5FA", "#A78BFA", "#6366F1"],
                labels={"property_name": "Live API property", "price_lakh": "Price (₹ lakh)"},
                text="price_lakh"
            )
            fig.update_traces(marker_line_width=0, texttemplate="₹%{y:.1f} L", textposition="outside")
            fig.update_layout(paper_bgcolor="rgba(255,255,255,0)", plot_bgcolor="rgba(255,255,255,0)", font=dict(color="#243B53", size=13), height=450, margin=dict(l=20, r=20, t=40, b=30), coloraxis_showscale=False, xaxis=dict(showgrid=False), yaxis=dict(showgrid=True, gridcolor="rgba(100,140,200,0.15)"), bargap=0.35)
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    else:
        st.info("Search properties above. This table and chart will populate from the live API results; CSV sample records are not used as comparables.")

    # Download report
    st.markdown("## 📥 Download your analysis")

    report = pd.DataFrame([{
        "location": location,
        "property_type": property_type,
        "asking_price_lakh": price_lakh,
        "predicted_price_lakh": round(predicted_lakh, 2),
        "area_sqft": area,
        "building_age": age,
        "price_per_sqft_rupees": round(price_per_sqft, 2),
        "monthly_rent_rupees": monthly_rent,
        "annual_rent_rupees": annual_rent,
        "gross_rental_yield_percent": round(gross_yield, 2)
    }])

    st.download_button(
        "Download property report (CSV)",
        data=report.to_csv(index=False).encode("utf-8"),
        file_name="smartproperty_ai_report.csv",
        mime="text/csv"
    )

    st.divider()
    st.caption(
        "Educational prototype only. The model trains on a very small "
        "illustrative dataset and may produce misleading estimates. "
        "It is not a verified market valuation or investment advice."
    )
    # Location map and neighbourhood insights
    st.divider()
    st.subheader("📍 Location & Neighbourhood Insights")

    st.write(
        "Explore the selected property location on Google Maps. "
        "Location results depend on Google Maps search data."
    )

    import urllib.parse
    import urllib.request
    import urllib.error

    maps_query = urllib.parse.quote(
        f"{location}, India"
    )

    st.link_button(
        "🗺️ View Neighbourhood on Google Maps",
        f"https://www.google.com/maps/search/?api=1&query={maps_query}",
        use_container_width=True
    )

    st.caption(
        "Note: This opens Google Maps in a new page. "
        "Nearby places and distances should be verified independently."
    )

    # =====================================================
    # HOME AFFORDABILITY & TRUE COST CALCULATOR
    # PROFESSIONAL DASHBOARD VERSION
    # =====================================================


with _sp_affordability:
    st.divider()
    st.markdown('<div id="affordability"></div>', unsafe_allow_html=True)
    st.header("🏡 Home Affordability & Loan Calculator")

    if _selected_is_international:
        st.warning("This calculator currently uses INR and Indian home-loan assumptions. It is not applied to the selected international listing; enter an Indian property selection before relying on these figures.")

    st.write(
        "Plan your home purchase by understanding your income, "
        "savings, loan EMI and additional property expenses."
    )

    st.info(
        "Educational estimates only. Actual home-loan eligibility, "
        "interest rates and purchase charges depend on the lender "
        "and applicable local rules."
    )

    # =====================================================
    # 1. SELECTED PROPERTY INFORMATION FROM YOUR PROJECT
    # =====================================================

    st.subheader("🏠 1. Selected Property Overview")

    property_data = _live_comparable_df.copy()
    if not property_data.empty:
        property_data = property_data[
            property_data["location"].astype(str).str.contains(re.escape(str(location)), case=False, na=False)
            | property_data["city"].astype(str).str.contains(re.escape(str(location)), case=False, na=False)
        ].copy()

    p1, p2, p3, p4 = st.columns(4)

    p1.metric("Selected Location", location)
    p2.metric("Property Type", property_type)
    p3.metric("Asking Price", f"₹{monthly_rent:,.0f} / month" if _is_rental_listing else (f"₹{price_lakh:,.2f} L" if price_lakh > 0 else "Not supplied"))
    p4.metric("Property Area", f"{area:,.0f} sq. ft." if area > 0 else "Not supplied")

    # Compare with current live API records
    if not property_data.empty:

        average_price = pd.to_numeric(property_data["price_lakh"], errors="coerce").median()
        average_rent = pd.to_numeric(property_data["monthly_rent"], errors="coerce").median()
        average_area = pd.to_numeric(property_data["area_sqft"], errors="coerce").median()

        st.markdown("#### 📊 Live Search Comparison")

        d1, d2, d3 = st.columns(3)

        d1.metric(
            "Median Live Property Price",
            f"₹{average_price:,.2f} L"
        )

        d2.metric(
            "Median Monthly Rent",
            f"₹{average_rent:,.0f}" if pd.notna(average_rent) else "Not supplied"
        )

        d3.metric(
            "Median Live Property Area",
            f"{average_area:,.0f} sq. ft."
        )

        st.caption(f"Comparison uses {len(property_data)} live API listing(s) from the current search for {location}.")

    else:
        average_price = None
        average_rent = None

        st.info("No live comparable API records are available yet. Run a property search above to populate this section.")

    # =====================================================
    # 2. YOUR FINANCIAL PROFILE
    # =====================================================

    st.divider()
    st.subheader("💰 2. Your Financial Profile")

    st.caption(
        "Enter your household income, current loan payments "
        "and savings to estimate your home-buying capacity."
    )

    col1, col2 = st.columns(2)

    with col1:

        monthly_income = st.number_input(
            "Monthly Household Income (₹)",
            min_value=0,
            value=80000,
            step=5000,
            key="aff_income",
            help="Total monthly income earned by all household members."
        )

        existing_emi = st.number_input(
            "Existing Monthly Loan EMIs (₹)",
            min_value=0,
            value=5000,
            step=1000,
            key="aff_existing_emi",
            help="Monthly payments for your existing loans."
        )

    with col2:

        savings = st.number_input(
            "Available Home-Buying Savings (₹)",
            min_value=0,
            value=1000000,
            step=50000,
            key="aff_savings",
            help="Savings available for your down payment and purchase costs."
        )

        monthly_maintenance = st.number_input(
            "Estimated Monthly Property Maintenance (₹)",
            min_value=0,
            value=3000,
            step=500,
            key="aff_maintenance",
            help="Estimated monthly society maintenance and property upkeep."
        )

    # =====================================================
    # 3. HOME LOAN CONFIGURATION
    # =====================================================

    st.divider()
    st.subheader("🏦 3. Home Loan Configuration")

    st.caption(
        "Choose your down payment, annual interest rate "
        "and repayment period."
    )

    col3, col4, col5 = st.columns(3)

    with col3:

        down_payment_percent = st.slider(
            "Down Payment (%)",
            min_value=10,
            max_value=50,
            value=20,
            key="aff_down_payment",
            help="Percentage of property price paid using your own money."
        )

    with col4:

        interest_rate = st.number_input(
            "Annual Home Loan Interest Rate (%)",
            min_value=1.0,
            max_value=20.0,
            value=8.5,
            step=0.25,
            key="aff_interest",
            help="Assumed yearly interest rate on your home loan."
        )

    with col5:

        loan_years = st.slider(
            "Loan Tenure (Years)",
            min_value=5,
            max_value=30,
            value=20,
            key="aff_tenure",
            help="Number of years taken to repay the loan."
        )

    # =====================================================
    # 4. ADDITIONAL PROPERTY PURCHASE COSTS
    # =====================================================

    st.divider()
    st.subheader("🧾 4. Additional Property Purchase Costs")

    st.caption(
        "Estimate additional expenses such as stamp duty, "
        "registration and other purchase-related charges."
    )

    purchase_cost_percent = st.number_input(
        "Estimated Additional Buying Costs (% of Property Price)",
        min_value=0.0,
        max_value=20.0,
        value=7.0,
        step=0.5,
        key="aff_purchase_costs",
        help="Estimated percentage for registration, stamp duty and other expenses."
    )

    st.caption(
        "This is an assumption. Actual government charges and "
        "other expenses may vary by location and property."
    )

    # =====================================================
    # 5. FINANCIAL CALCULATIONS
    # =====================================================

    monthly_rate = interest_rate / 1200
    number_of_payments = loan_years * 12

    if monthly_rate > 0:

        emi_factor = (
            monthly_rate * (1 + monthly_rate) ** number_of_payments
            / ((1 + monthly_rate) ** number_of_payments - 1)
        )

    else:

        emi_factor = 1 / number_of_payments

    # Assumed 35% monthly income limit
    assumed_income_limit = monthly_income * 0.35

    available_monthly_emi = max(
        0,
        assumed_income_limit - existing_emi - monthly_maintenance
    )

    affordable_loan = (
        available_monthly_emi / emi_factor
        if emi_factor > 0 else 0
    )

    down_fraction = down_payment_percent / 100
    cost_fraction = purchase_cost_percent / 100

    # Income-based property budget
    income_budget = (
        affordable_loan / (1 - down_fraction)
        if down_fraction < 1 else 0
    )

    # Savings-based property budget
    cash_budget = (
        savings / (down_fraction + cost_fraction)
        if down_fraction + cost_fraction > 0 else 0
    )

    # Final estimated maximum budget
    estimated_home_budget = min(income_budget, cash_budget)

    estimated_down_payment = estimated_home_budget * down_fraction
    estimated_extra_costs = estimated_home_budget * cost_fraction

    estimated_loan = max(
        0,
        estimated_home_budget - estimated_down_payment
    )

    estimated_emi = estimated_loan * emi_factor

    estimated_monthly_total = (
        estimated_emi + monthly_maintenance + existing_emi
    )

    total_interest = (
        estimated_emi * number_of_payments - estimated_loan
    )

    total_loan_repayment = estimated_emi * number_of_payments

    initial_cash_required = (
        estimated_down_payment + estimated_extra_costs
    )

    remaining_savings = savings - initial_cash_required

    # =====================================================
    # 6. AFFORDABILITY RESULTS
    # =====================================================

    st.divider()
    st.subheader("📊 5. Your Home Affordability Results")

    st.caption(
        "These results estimate the home price you may afford "
        "based on your financial inputs and selected loan settings."
    )

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "Maximum Estimated Home Budget",
        f"₹{estimated_home_budget / 100000:.2f} L"
    )

    r2.metric(
        "Estimated Home Loan Amount",
        f"₹{estimated_loan / 100000:.2f} L"
    )

    r3.metric(
        "Estimated Monthly EMI",
        f"₹{estimated_emi:,.0f}"
    )

    r4, r5, r6 = st.columns(3)

    r4.metric(
        "Required Down Payment",
        f"₹{estimated_down_payment:,.0f}"
    )

    r5.metric(
        "Estimated Buying Expenses",
        f"₹{estimated_extra_costs:,.0f}"
    )

    r6.metric(
        "Total Initial Cash Required",
        f"₹{initial_cash_required:,.0f}"
    )

    # =====================================================
    # 7. SELECTED PROPERTY AFFORDABILITY CHECK
    # =====================================================

    st.divider()
    st.subheader("🔍 6. Can You Afford This Selected Property?")

    selected_price = price_lakh * 100000

    selected_down_payment = selected_price * down_fraction
    selected_extra_cost = selected_price * cost_fraction

    selected_loan = selected_price - selected_down_payment

    selected_emi = selected_loan * emi_factor

    selected_initial_cash = (
        selected_down_payment + selected_extra_cost
    )

    selected_monthly_outgo = (
        selected_emi + monthly_maintenance + existing_emi
    )

    selected_income_ratio = (
        selected_monthly_outgo / monthly_income * 100
        if monthly_income > 0 else 0
    )

    cash_shortfall = max(0, selected_initial_cash - savings)

    budget_difference = estimated_home_budget - selected_price

    a1, a2, a3 = st.columns(3)

    a1.metric(
        "Selected Property Price",
        f"₹{selected_price / 100000:.2f} L"
    )

    a2.metric(
        "Estimated EMI for This Property",
        f"₹{selected_emi:,.0f}"
    )

    a3.metric(
        "Initial Cash Required",
        f"₹{selected_initial_cash:,.0f}"
    )

    if selected_price <= estimated_home_budget and cash_shortfall == 0:

        st.success(
            "The selected property is within your estimated "
            "income-based budget and available savings."
        )

    elif selected_price > estimated_home_budget:

        st.warning(
            f"The selected property is approximately "
            f"₹{abs(budget_difference) / 100000:.2f} lakh "
            "above your estimated affordable budget."
        )

    else:

        st.warning(
            f"You need approximately ₹{cash_shortfall:,.0f} "
            "more savings for the estimated initial payment."
        )

    st.metric(
        "Monthly Housing Outgo as % of Income",
        f"{selected_income_ratio:.1f}%"
    )

    # =====================================================
    # 8. LOAN REPAYMENT SUMMARY
    # =====================================================

    st.divider()
    st.subheader("📈 7. Loan Repayment Summary")

    loan1, loan2, loan3 = st.columns(3)

    loan1.metric(
        "Total Loan Repayment",
        f"₹{total_loan_repayment:,.0f}"
    )

    loan2.metric(
        "Total Estimated Interest",
        f"₹{total_interest:,.0f}"
    )

    loan3.metric(
        "Loan Duration",
        f"{loan_years} Years"
    )

    st.caption(
        "Total repayment includes the estimated principal "
        "and interest across the selected loan tenure."
    )

    # =====================================================
    # 9. VISUAL FINANCIAL ANALYSIS
    # =====================================================

    st.divider()
    st.subheader("📊 8. Visual Financial Analysis")

    chart1, chart2 = st.columns(2)

    with chart1:


        st.markdown("#### 🏦 Loan Principal vs Interest")

        loan_data = pd.DataFrame({
            "Category": ["Loan Principal", "Total Interest"],
            "Amount": [
                estimated_loan,
                max(0, total_interest)
            ]
        })

        fig1 = px.pie(
            loan_data,
            names="Category",
            values="Amount",
            hole=0.65,
            color="Category",
            color_discrete_sequence=["#60A5FA", "#A78BFA"]
        )

        fig1.update_traces(
            textinfo="percent",
            textfont_size=15,
            marker=dict(
                line=dict(
                    color="rgba(255,255,255,0.8)",
                    width=3
                )
            ),
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Amount: ₹%{value:,.0f}<br>"
                "Percentage: %{percent}"
                "<extra></extra>"
            )
        )

        fig1.update_layout(
            paper_bgcolor="rgba(255,255,255,0)",
            plot_bgcolor="rgba(255,255,255,0)",
            font=dict(color="#243B53", size=13),
            height=400,
            showlegend=True,
            legend=dict(
                orientation="h",
                y=-0.08,
                x=0.5,
                xanchor="center"
            ),
            margin=dict(l=15, r=15, t=30, b=30)
        )

        st.plotly_chart(
            fig1,
            use_container_width=True,
            config={"displayModeBar": False}
        )
  

    with chart2:

        st.markdown("#### 💳 Monthly Expense Breakdown")

        expense_data = pd.DataFrame({
            "Expense": [
                "New Home EMI",
                "Existing EMIs",
                "Maintenance"
            ],
            "Amount": [
                estimated_emi,
                existing_emi,
                monthly_maintenance
            ]
        })

        fig2 = px.bar(
            expense_data,
            x="Amount",
            y="Expense",
            orientation="h",
            color="Expense",
            text="Amount",
            color_discrete_sequence=[
                "#60A5FA",
                "#A78BFA",
                "#34D399"
            ]
        )

        fig2.update_traces(
            texttemplate="₹%{x:,.0f}",
            textposition="outside",
            marker_line_width=0
        )

        fig2.update_layout(
            paper_bgcolor="rgba(255,255,255,0)",
            plot_bgcolor="rgba(255,255,255,0)",
            font=dict(color="#243B53", size=13),
            showlegend=False,
            height=400,
            margin=dict(l=20, r=50, t=30, b=20),
            xaxis=dict(
                title="Monthly Amount (₹)",
                showgrid=True,
                gridcolor="rgba(100,140,200,0.15)"
            ),
            yaxis=dict(showgrid=False)
        )

        st.plotly_chart(
            fig2,
            use_container_width=True,
            config={"displayModeBar": False}
        )
    

    # =====================================================
    # 10. FINANCIAL RECOMMENDATION
    # =====================================================

    st.divider()
    st.subheader("💡 9. Financial Recommendation")

    if monthly_income == 0:

        st.warning(
            "Enter your monthly household income "
            "to calculate your affordability."
        )

    elif estimated_home_budget <= 0:

        st.warning(
            "Your current income or savings may not be "
            "sufficient for the selected loan assumptions. "
            "Review your financial inputs."
        )

    else:

        if selected_price <= estimated_home_budget and cash_shortfall == 0:

            st.success(
                "Your selected property fits within the "
                "calculator's estimated budget and savings limit."
            )

        else:

            st.info(
                "Consider a lower-priced property, a larger "
                "down payment or additional savings."
            )

    st.write("### Understanding Your Results")

    st.markdown(
        """
    - **Home Budget:** Estimated maximum property price.
    - **Down Payment:** Your contribution towards the property.
    - **Loan Amount:** Estimated amount borrowed from a lender.
    - **EMI:** Monthly principal and interest repayment.
    - **Buying Expenses:** Estimated additional purchase costs.
    - **Total Monthly Outgo:** New EMI, existing EMIs and maintenance.
    """
    )

    # =====================================================
    # 11. DOWNLOAD FINANCIAL REPORT
    # =====================================================

    st.divider()
    st.subheader("📥 10. Download Your Financial Report")

    financial_report = pd.DataFrame([{
        "Location": location,
        "Property Type": property_type,
        "Property Price (₹)": selected_price,
        "Monthly Income (₹)": monthly_income,
        "Existing EMIs (₹)": existing_emi,
        "Available Savings (₹)": savings,
        "Down Payment (%)": down_payment_percent,
        "Interest Rate (%)": interest_rate,
        "Loan Tenure (Years)": loan_years,
        "Estimated Home Budget (₹)": estimated_home_budget,
        "Estimated Loan (₹)": estimated_loan,
        "Estimated Monthly EMI (₹)": estimated_emi,
        "Estimated Buying Costs (₹)": estimated_extra_costs,
        "Initial Cash Required (₹)": selected_initial_cash,
        "Total Monthly Outgo (₹)": selected_monthly_outgo,
        "Estimated Total Interest (₹)": total_interest
    }])

    st.download_button(
        "📄 Download Home Affordability Report (CSV)",
        data=financial_report.to_csv(index=False).encode("utf-8"),
        file_name="home_affordability_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "All figures are estimates based on user inputs and "
        "illustrative assumptions. This tool is not a bank approval, "
        "loan offer, property valuation or financial advice."
    )


with _sp_risk:
    # ==========================================
    # SMART PROPERTY ANALYZER — LIVE API INSIGHTS
    # ==========================================

    st.divider()
    st.header("🏡 Smart Property Risk & Opportunity Analyzer")
    st.write("Review the current live search results and the selected property's available listing facts.")
    st.subheader("📍 1. Live Locality & Listing Analysis")

    if _live_comparable_df.empty:
        st.info("Search a property above to generate live locality and listing insights. The dashboard will not substitute old CSV locality records.")
    else:
        _api_rows = _live_comparable_df.copy()
        _api_prices = pd.to_numeric(_api_rows.get("price_lakh"), errors="coerce")
        _api_areas = pd.to_numeric(_api_rows.get("area_sqft"), errors="coerce")
        _api_rents = pd.to_numeric(_api_rows.get("monthly_rent"), errors="coerce")
        _api_types = _api_rows.get("property_type", pd.Series(dtype=str)).dropna().astype(str)
        _api_bhk = pd.to_numeric(_api_rows.get("bedrooms"), errors="coerce")
        _median_price = _api_prices.median() if not _api_prices.empty else float("nan")
        _median_area = _api_areas.median() if not _api_areas.empty else float("nan")
        _median_rent = _api_rents.median() if not _api_rents.empty else float("nan")
        _median_bhk = _api_bhk.median() if not _api_bhk.empty else float("nan")
        _l1, _l2, _l3, _l4 = st.columns(4)
        _l1.metric("Live Listings Analysed", len(_api_rows))
        _l2.metric("Median Asking Price", f"₹{_median_price:,.1f} L" if pd.notna(_median_price) else "Not supplied")
        _l3.metric("Median Area", f"{_median_area:,.0f} sq. ft." if pd.notna(_median_area) else "Not supplied")
        _l4.metric("Median Bedrooms", f"{_median_bhk:.1f} BHK" if pd.notna(_median_bhk) else "Not supplied")
        if pd.notna(_median_rent):
            st.metric("Median Monthly Rent supplied by API", f"₹{_median_rent:,.0f}")
        if not _api_types.empty:
            _type_counts = _api_types.value_counts().rename_axis("Property Type").reset_index(name="Listings")
            st.markdown("#### Property mix in current API results")
            _type_fig = px.pie(_type_counts, names="Property Type", values="Listings", hole=0.55)
            _type_fig.update_layout(paper_bgcolor="rgba(255,255,255,0)", plot_bgcolor="rgba(255,255,255,0)", font=dict(color="#243B53"), height=340)
            st.plotly_chart(_type_fig, use_container_width=True, config={"displayModeBar": False})
        st.caption("Only fields returned by the live listing provider are analysed. Water supply, power cuts, internet quality and hospital distance are not inferred when the API does not provide them.")
        with st.expander("View normalised live API listing data"):
            _show_cols = [c for c in ["property_name", "location", "property_type", "price_lakh", "area_sqft", "monthly_rent", "building_age", "bedrooms", "price_per_sqft"] if c in _api_rows.columns]
            st.dataframe(_api_rows[_show_cols], use_container_width=True, hide_index=True)


    # ==========================================
    # FEATURE 2: FUTURE INVESTMENT ANALYSIS
    # ==========================================

    st.divider()
    st.markdown('<div id="investment-analysis"></div>', unsafe_allow_html=True)
    st.subheader("📈 2. Future Investment Analysis")

    st.write(
        "Estimate possible future property values "
        "using different annual growth assumptions."
    )

    col3, col4 = st.columns(2)

    with col3:
        property_price = st.number_input(
            "Current Property Price (₹ lakh)",
            min_value=1.0,
            value=max(1.0, float(price_lakh)) if price_lakh > 0 else 50.0,
            step=1.0,
            key="new_property_price"
        )

        monthly_rent = st.number_input(
            "Expected Monthly Rent (₹)",
            min_value=0,
            value=max(0, int(monthly_rent)),
            step=1000,
            key="new_monthly_rent"
        )

    with col4:
        annual_expenses = st.number_input(
            "Annual Maintenance and Other Costs (₹)",
            min_value=0,
            value=30000,
            step=5000,
            key="new_annual_expenses"
        )

        years = st.slider(
            "Investment Period (Years)",
            min_value=1,
            max_value=10,
            value=5,
            key="new_investment_years"
        )

    st.caption(
        "Growth rates below are assumptions, not predictions "
        "based on verified market data."
    )

    col5, col6, col7 = st.columns(3)

    with col5:
        conservative_growth = st.number_input(
            "Conservative Growth (%)",
            min_value=-20.0,
            max_value=30.0,
            value=2.0,
            step=1.0,
            key="new_conservative_growth"
        )

    with col6:
        base_growth = st.number_input(
            "Base Growth (%)",
            min_value=-20.0,
            max_value=30.0,
            value=5.0,
            step=1.0,
            key="new_base_growth"
        )

    with col7:
        optimistic_growth = st.number_input(
            "Optimistic Growth (%)",
            min_value=-20.0,
            max_value=30.0,
            value=8.0,
            step=1.0,
            key="new_optimistic_growth"
        )

    # Estimate future prices using compound growth.
    current_price_rupees = property_price * 100000

    scenarios = {
        "Conservative": conservative_growth,
        "Base": base_growth,
        "Optimistic": optimistic_growth
    }

    results = []

    for scenario, growth in scenarios.items():
        future_value = current_price_rupees * (
            1 + growth / 100
        ) ** years

        results.append({
            "Scenario": scenario,
            "Annual Growth (%)": growth,
            "Future Property Value (₹ lakh)": round(
                future_value / 100000, 2
            ),
            "Price Change (₹ lakh)": round(
                (future_value - current_price_rupees) / 100000,
                2
            )
        })

    st.write(f"### Estimated Value After {years} Years")

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    # Calculate estimated net rental yield.
    annual_rent = monthly_rent * 12
    net_annual_rent = annual_rent - annual_expenses

    net_rental_yield = (
        net_annual_rent / current_price_rupees
    ) * 100

    st.metric(
        "Estimated Net Rental Yield",
        f"{net_rental_yield:.2f}%"
    )

    st.metric(
        "Estimated Annual Rent After Expenses",
        f"₹{net_annual_rent:,.0f}"
    )

    st.caption(
        "Net rental yield here deducts only the expenses entered. "
        "It excludes loan interest, taxes, vacancy and other "
        "costs unless included above. Future values are estimates, "
        "not guaranteed returns."
    )


    # Voice conversation and audio playback are embedded in the main India property-search panel.

    # Premium blue liquid-orb signature + branded closing section
    st.components.v1.html(r"""
<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}
html,body{margin:0;background:transparent;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","Helvetica Neue",Inter,sans-serif}
.orb-scene{--px:50%;--py:50%;position:relative;isolation:isolate;min-height:420px;margin:28px 0 18px;padding:28px 18px 24px;overflow:hidden;border-radius:32px;border:1px solid rgba(255,255,255,.92);background:radial-gradient(ellipse at var(--px) var(--py),rgba(115,202,255,.24),transparent 34%),radial-gradient(ellipse at 50% 12%,rgba(255,255,255,.84),rgba(207,231,251,.43) 43%,rgba(225,236,250,.42) 78%),linear-gradient(135deg,rgba(255,255,255,.52),rgba(213,231,250,.30) 52%,rgba(240,244,255,.48));box-shadow:0 28px 68px rgba(46,94,150,.13),0 0 0 1px rgba(255,255,255,.34),inset 0 2px 0 rgba(255,255,255,.98),inset 0 -18px 38px rgba(82,139,196,.10);backdrop-filter:blur(30px) saturate(175%);-webkit-backdrop-filter:blur(30px) saturate(175%);text-align:center;opacity:0;transform:translateY(22px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.8,.2,1)}
.orb-scene.visible{opacity:1;transform:translateY(0)}
.orb-scene:before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;border-radius:inherit;background:linear-gradient(115deg,transparent 12%,rgba(255,255,255,.54) 48%,transparent 72%);transform:translateX(-110%);animation:orb-panel-glint 9s ease-in-out infinite}.orb-scene:after{content:"";position:absolute;inset:1px;z-index:0;pointer-events:none;border-radius:inherit;background:radial-gradient(circle at 16% 78%,rgba(255,255,255,.65),transparent 18%),radial-gradient(circle at 88% 22%,rgba(126,190,255,.18),transparent 22%),linear-gradient(145deg,rgba(255,255,255,.22),transparent 42%,rgba(255,255,255,.16));box-shadow:inset 0 1px 0 rgba(255,255,255,.95),inset 0 -1px 0 rgba(255,255,255,.62)}.orb-scene>*{position:relative;z-index:2}.glass-float{position:absolute!important;z-index:1!important;pointer-events:none;border:1px solid rgba(255,255,255,.88);background:linear-gradient(145deg,rgba(255,255,255,.48),rgba(190,220,250,.12));box-shadow:inset 0 1px 1px rgba(255,255,255,.95),0 18px 38px rgba(74,126,183,.10);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);transform-style:preserve-3d;will-change:transform}.glass-float.one{width:74px;height:74px;left:9%;top:34%;border-radius:22px;transform:rotateX(58deg) rotateZ(35deg);animation:glass-float-one 9s ease-in-out infinite}.glass-float.two{width:42px;height:42px;right:12%;top:28%;border-radius:14px;transform:rotateX(55deg) rotateZ(-28deg);animation:glass-float-two 7.5s ease-in-out infinite}.glass-float.three{width:24px;height:24px;right:22%;bottom:16%;border-radius:9px;transform:rotate(38deg);animation:glass-float-two 8.5s ease-in-out -2s infinite}
.orb-kicker{margin:0 0 7px;color:#54769c;font-size:10px;font-weight:850;letter-spacing:.22em;text-transform:uppercase}
.orb-heading{margin:0;color:#173a61;font-size:clamp(21px,3.4vw,30px);font-weight:850;letter-spacing:-.045em}
.orb-stage{position:relative;height:235px;max-width:650px;margin:0 auto;display:grid;place-items:center;perspective:1000px;touch-action:pan-y}
.blue-orb{position:absolute;width:clamp(155px,24vw,215px);aspect-ratio:1;border:1px solid rgba(255,255,255,.82);border-radius:50%;transform-style:preserve-3d;will-change:transform;transition:transform .42s cubic-bezier(.2,.7,.25,1);background:radial-gradient(circle at 29% 19%,rgba(255,255,255,.98) 0 3%,rgba(214,247,255,.88) 9%,rgba(120,213,255,.32) 22%,transparent 32%),radial-gradient(ellipse at 35% 35%,rgba(170,239,255,.92) 0%,rgba(67,190,255,.82) 25%,rgba(18,125,226,.88) 54%,rgba(8,73,165,.92) 76%,rgba(8,46,112,.96) 100%);box-shadow:inset -19px -22px 36px rgba(0,27,105,.42),inset 11px 10px 25px rgba(255,255,255,.92),inset 0 0 0 5px rgba(255,255,255,.10),0 24px 56px rgba(0,91,205,.24),0 0 68px rgba(36,158,255,.28);backdrop-filter:blur(2px);animation:blue-orb-drift 7.5s ease-in-out infinite}
.blue-orb:before{content:"";position:absolute;inset:5%;border-radius:50%;background:conic-gradient(from 10deg,transparent 0 18%,rgba(255,255,255,.68) 25%,transparent 34% 57%,rgba(108,226,255,.58) 67%,transparent 76%);filter:blur(2px);mix-blend-mode:screen;will-change:transform;animation:blue-orb-current 18s linear infinite}
.blue-orb:after{content:"";position:absolute;inset:12% 8% 35% 12%;border-radius:50%;background:linear-gradient(145deg,rgba(255,255,255,.76),rgba(255,255,255,.08) 48%,transparent 72%);filter:blur(2px);transform:rotate(-24deg);will-change:transform,opacity;animation:blue-orb-shimmer 7s ease-in-out infinite}
.orb-ring{position:absolute;width:clamp(195px,34vw,290px);height:clamp(70px,12vw,100px);border:2px solid rgba(255,255,255,.70);border-left-color:rgba(26,133,255,.75);border-right-color:rgba(56,194,255,.85);border-radius:50%;transform:translateZ(0) rotate(-16deg);box-shadow:0 4px 12px rgba(0,91,205,.12);will-change:transform;animation:orb-ring-turn 22s linear infinite}
.orb-ring.ring-two{width:clamp(210px,37vw,315px);height:clamp(84px,14vw,116px);transform:translateZ(0) rotate(23deg);border-color:rgba(255,255,255,.4);border-top-color:rgba(27,126,255,.72);will-change:transform;animation-name:orb-ring-turn-reverse;animation-duration:28s}
.orb-caption{position:relative;z-index:2;margin:0 auto;color:#54769c;font-size:11px;letter-spacing:.12em;font-weight:750}
.foot{--foot-x:50%;position:relative;isolation:isolate;overflow:hidden;margin:14px 0 6px;padding:32px 18px 25px;border:1px solid rgba(255,255,255,.94);border-radius:28px;color:#1c3553;background:radial-gradient(ellipse at var(--foot-x) 0%,rgba(255,255,255,.88),transparent 48%),radial-gradient(ellipse at 88% 110%,rgba(146,194,241,.22),transparent 40%),linear-gradient(135deg,rgba(255,255,255,.64),rgba(226,239,252,.38) 52%,rgba(255,255,255,.56));box-shadow:0 26px 58px rgba(49,83,124,.13),0 0 0 1px rgba(255,255,255,.34),inset 0 2px 2px rgba(255,255,255,.98),inset 0 -12px 28px rgba(91,133,180,.09);backdrop-filter:blur(34px) saturate(185%);-webkit-backdrop-filter:blur(34px) saturate(185%);text-align:center;transform-style:preserve-3d;transition:transform .5s cubic-bezier(.2,.8,.2,1),box-shadow .5s ease}.foot:before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;border-radius:inherit;background:linear-gradient(112deg,transparent 18%,rgba(255,255,255,.78) 48%,transparent 70%);transform:translateX(-130%);animation:foot-glass-sweep 11s ease-in-out infinite}.foot:after{content:"";position:absolute;z-index:0;pointer-events:none;width:250px;height:180px;right:-55px;top:-95px;border:1px solid rgba(255,255,255,.78);border-radius:50%;background:radial-gradient(circle at 32% 28%,rgba(255,255,255,.8),rgba(147,201,248,.18) 40%,rgba(255,255,255,.05) 70%);box-shadow:inset 0 2px 14px rgba(255,255,255,.82),0 14px 35px rgba(88,140,193,.10);will-change:transform;animation:foot-orb-drift 16s ease-in-out infinite}.foot>*{position:relative;z-index:2}.foot:hover{transform:translateY(-3px) perspective(1000px) rotateX(1deg);box-shadow:0 32px 68px rgba(49,83,124,.17),0 0 28px rgba(163,205,244,.20),inset 0 2px 2px rgba(255,255,255,.98)}.foot-crystal{position:absolute!important;z-index:1!important;pointer-events:none;width:52px;height:52px;left:8%;top:24%;border:1px solid rgba(255,255,255,.9);border-radius:15px;background:linear-gradient(145deg,rgba(255,255,255,.7),rgba(168,207,244,.12));box-shadow:inset 0 1px 1px white,0 14px 28px rgba(74,126,183,.12);backdrop-filter:blur(12px);transform:rotateX(55deg) rotateY(15deg) rotateZ(35deg);animation:glass-float-one 9s ease-in-out infinite}.brand{margin:0;color:#172d49;font-size:clamp(25px,4vw,38px);font-weight:850;letter-spacing:-.055em;text-shadow:0 1px 0 rgba(255,255,255,.9)}.brand span{color:#5b8fc4}
.tag{margin:9px auto 0;max-width:530px;color:#526b87;font-size:13px;line-height:1.6}
.rule{width:min(420px,70%);height:1px;margin:22px auto 16px;background:linear-gradient(90deg,transparent,rgba(93,135,179,.42),transparent)}
.footnote{margin:0;color:#68819d;font-size:10px;letter-spacing:.18em;text-transform:uppercase}
@keyframes blue-orb-drift{0%,100%{transform:translate3d(0,5px,0) scale(.98)}50%{transform:translate3d(0,-9px,0) scale(1.025)}}
@keyframes blue-orb-current{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
@keyframes blue-orb-shimmer{0%,100%{opacity:.55;transform:rotate(-24deg) translate3d(-3px,0,0)}50%{opacity:.95;transform:rotate(-24deg) translate3d(5px,2px,0)}}
@keyframes orb-ring-turn{from{transform:translateZ(0) rotate(-16deg)}to{transform:translateZ(0) rotate(344deg)}}
@keyframes orb-ring-turn-reverse{from{transform:translateZ(0) rotate(23deg)}to{transform:translateZ(0) rotate(-337deg)}}
@keyframes orb-panel-glint{0%,60%,100%{transform:translateX(-110%);opacity:.3}82%{transform:translateX(110%);opacity:.8}}
@keyframes glass-float-one{0%,100%{transform:translate3d(0,8px,0) rotateX(58deg) rotateZ(35deg)}50%{transform:translate3d(0,-13px,0) rotateX(58deg) rotateZ(40deg)}}
@keyframes glass-float-two{0%,100%{transform:translate3d(0,5px,0) rotateX(55deg) rotateZ(-28deg)}50%{transform:translate3d(0,-11px,0) rotateX(55deg) rotateZ(-35deg)}}
@keyframes foot-glass-sweep{0%,66%,100%{transform:translateX(-130%);opacity:.18}82%{transform:translateX(130%);opacity:.72}}
@keyframes foot-orb-drift{0%,100%{transform:translate3d(0,0,0) scale(1)}50%{transform:translate3d(-14px,12px,0) scale(1.06)}}
@media(max-width:600px){.orb-scene{min-height:370px;padding:24px 12px 20px;border-radius:24px}.orb-stage{height:205px}.glass-float.one{width:44px;height:44px;left:4%;top:38%}.glass-float.two{width:30px;height:30px;right:5%;top:26%}.foot{padding:28px 12px 22px;border-radius:22px}.foot-crystal{width:32px;height:32px;left:5%;top:16%}.foot:after{width:160px;height:130px;right:-60px;top:-75px}}
@media(prefers-reduced-motion:reduce){
  .orb-scene{transition-duration:1.2s!important}
  .orb-scene:before{animation-duration:16s!important}
  .glass-float.one,.glass-float.two,.glass-float.three{animation-duration:14s!important}
  .blue-orb{animation-duration:12s!important}
  .orb-ring{animation-duration:28s!important}
  .foot:before{animation-duration:18s!important}
  .foot:after{animation-duration:18s!important}
}
</style></head><body>
<section class="orb-scene" id="orbScene" aria-label="SmartProperty AI animated blue liquid orb">
<div class="glass-float one" aria-hidden="true"></div><div class="glass-float two" aria-hidden="true"></div><div class="glass-float three" aria-hidden="true"></div>
<p class="orb-kicker">A smarter world of property</p>
<h2 class="orb-heading">Discover a brighter place to call home</h2>
<div class="orb-stage"><div class="orb-ring ring-two"></div><div class="orb-ring"></div><div class="blue-orb" id="blueOrb"></div></div>
<p class="orb-caption">DISCOVER · ANALYSE · INVEST</p>
</section>
<footer class="foot" id="foot"><div class="foot-crystal" aria-hidden="true"></div><h2 class="brand">SmartProperty <span>AI</span></h2><p class="tag">Discover with clarity. Analyse with confidence. Find a place to call yours.</p><div class="rule"></div><p class="footnote">Intelligent Property Discovery · India</p></footer>
<script>
(()=>{const s=document.getElementById('orbScene'),o=document.getElementById('blueOrb');if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){s.classList.add('visible');io.disconnect()}}),{threshold:.12});io.observe(s)}else s.classList.add('visible');let raf=0;s.addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;const r=s.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;cancelAnimationFrame(raf);raf=requestAnimationFrame(()=>{o.style.transform=`rotateX(${(.5-y)*17}deg) rotateY(${(x-.5)*20}deg) translateZ(12px)`;s.style.setProperty('--px',(x*100)+'%');s.style.setProperty('--py',(y*100)+'%')})});s.addEventListener('pointerleave',()=>{o.style.transform='';s.style.setProperty('--px','50%');s.style.setProperty('--py','50%')})})();
</script></body></html>
""", height=710, scrolling=False)

    # Final visible full-page motion layer (added after all previous CSS).
    st.markdown(r"""
<style>
/* ===============================================================
   SMARTPROPERTY AI — FOUR FULL-PAGE 3D MOTION ENVIRONMENTS
   1) floating glass orbs  2) liquid glass waves
   3) orbital glass rings 4) luminous AI energy sphere

   Important layering fix:
   The earlier background was attached to .stApp, underneath
   Streamlit's opaque AppViewContainer. These layers are attached
   to the actual AppViewContainer and Main surfaces instead.
   Only transform/opacity are animated for smoother compositing.
================================================================ */

/* Put the animation layers inside the visible Streamlit surface. */
.stApp [data-testid="stAppViewContainer"] {
    position: relative !important;
    isolation: isolate !important;
    z-index: auto !important;
    background: transparent !important;
}
.stApp [data-testid="stAppViewContainer"] > header,
.stApp [data-testid="stMain"] {
    position: relative !important;
    z-index: 1 !important;
    background: transparent !important;
}
.stApp [data-testid="stMain"] {
    isolation: isolate !important;
}
.stApp [data-testid="stMainBlockContainer"] {
    position: relative !important;
    z-index: 1 !important;
}

/* A. FLOATING GLASS ORBS — multiple independently highlighted spheres. */
.stApp [data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: -7vh -5vw;
    z-index: 0;
    pointer-events: none;
    opacity: .48;
    background:
      radial-gradient(circle 74px at 13% 31%,
        rgba(255,255,255,.96) 0 3%,
        rgba(222,249,255,.84) 7%,
        rgba(120,211,255,.46) 20%,
        rgba(48,142,224,.16) 43%,
        rgba(255,255,255,.24) 58%,
        transparent 72%),
      radial-gradient(circle 39px at 83% 24%,
        rgba(255,255,255,.98) 0 4%,
        rgba(213,246,255,.82) 11%,
        rgba(105,190,255,.40) 34%,
        rgba(68,129,226,.14) 57%,
        transparent 74%),
      radial-gradient(circle 52px at 76% 76%,
        rgba(255,255,255,.94) 0 3%,
        rgba(223,245,255,.72) 10%,
        rgba(128,187,255,.38) 35%,
        rgba(89,127,220,.13) 60%,
        transparent 76%),
      radial-gradient(circle 24px at 27% 83%,
        rgba(255,255,255,.98) 0 5%,
        rgba(169,226,255,.68) 22%,
        rgba(85,164,244,.20) 52%,
        transparent 76%),
      radial-gradient(ellipse at 18% 42%,
        rgba(115,201,255,.13), transparent 30%),
      radial-gradient(ellipse at 82% 70%,
        rgba(145,181,255,.12), transparent 32%);
    background-repeat: no-repeat;
    transform: translate3d(0,0,0);
    transform-origin: 50% 50%;
    backface-visibility: hidden;
    will-change: transform;
    animation: sp-orbs-float 25s cubic-bezier(.42,0,.58,1) infinite alternate;
}

/* B. ORBITAL RINGS — glass-like elliptical paths with two orbit directions. */
.stApp [data-testid="stAppViewContainer"]::after {
    content: "";
    position: fixed;
    inset: -10vh -8vw;
    z-index: 0;
    pointer-events: none;
    opacity: .28;
    background:
      radial-gradient(ellipse 31vw 10vw at 76% 37%,
        transparent 61%,
        rgba(255,255,255,.68) 62%,
        rgba(113,190,255,.38) 63%,
        transparent 65%),
      radial-gradient(ellipse 35vw 12vw at 76% 37%,
        transparent 65%,
        rgba(111,183,255,.36) 66%,
        rgba(255,255,255,.54) 66.5%,
        transparent 68%),
      radial-gradient(ellipse 24vw 8vw at 20% 76%,
        transparent 62%,
        rgba(255,255,255,.50) 63%,
        rgba(110,182,255,.24) 64%,
        transparent 66%),
      radial-gradient(ellipse at 50% 50%,
        transparent 30%,
        rgba(255,255,255,.035) 48%,
        transparent 68%);
    background-repeat: no-repeat;
    transform: translate3d(0,0,0) rotate(-7deg);
    transform-origin: 50% 50%;
    backface-visibility: hidden;
    will-change: transform;
    animation: sp-orbital-drift 44s linear infinite;
}

/* C. LIQUID GLASS WAVES — flowing translucent ribbon contours. */
.stApp [data-testid="stMain"]::before {
    content: "";
    position: fixed;
    inset: -12vh -18vw;
    z-index: 0;
    pointer-events: none;
    opacity: .19;
    background:
      repeating-linear-gradient(
        157deg,
        transparent 0 34px,
        rgba(255,255,255,.58) 35px,
        rgba(105,181,248,.25) 37px,
        transparent 40px 69px
      ),
      repeating-linear-gradient(
        23deg,
        transparent 0 56px,
        rgba(255,255,255,.42) 57px,
        rgba(136,192,255,.18) 59px,
        transparent 62px 98px
      ),
      radial-gradient(ellipse at 52% 52%,
        rgba(127,204,255,.18), transparent 54%);
    background-size: 100% 100%;
    transform: translate3d(-2%,0,0) rotate(-4deg) scale(1.02);
    transform-origin: 50% 50%;
    backface-visibility: hidden;
    will-change: transform;
    animation: sp-liquid-flow 32s cubic-bezier(.45,.05,.55,.95) infinite alternate;
}

/* D. AI ENERGY SPHERE — a luminous glass core with a soft outer halo. */
.stApp [data-testid="stMain"]::after {
    content: "";
    position: fixed;
    width: min(42vw, 520px);
    height: min(42vw, 520px);
    min-width: 250px;
    min-height: 250px;
    right: -5vw;
    top: 24vh;
    z-index: 0;
    pointer-events: none;
    opacity: .25;
    border-radius: 50%;
    background:
      radial-gradient(circle at 34% 27%,
        rgba(255,255,255,.98) 0 2%,
        rgba(233,251,255,.90) 5%,
        rgba(160,230,255,.68) 12%,
        rgba(74,177,255,.42) 25%,
        rgba(44,121,224,.22) 43%,
        rgba(35,92,188,.08) 57%,
        transparent 70%),
      radial-gradient(ellipse at 60% 70%,
        rgba(24,92,207,.30), transparent 58%),
      radial-gradient(circle at 50% 50%,
        transparent 58%,
        rgba(255,255,255,.44) 59%,
        rgba(105,188,255,.20) 60%,
        transparent 64%);
    box-shadow:
      inset -18px -20px 38px rgba(37,111,202,.12),
      inset 12px 10px 28px rgba(255,255,255,.20);
    transform: translate3d(0,0,0) scale(.96);
    transform-origin: 50% 50%;
    backface-visibility: hidden;
    will-change: transform, opacity;
    animation: sp-energy-breathe 19s ease-in-out infinite alternate;
}

/* Content and interactive widgets always remain above decorative layers. */
.stApp [data-testid="stMainBlockContainer"],
.stApp [data-testid="stHeader"],
.stApp [data-testid="stToolbar"],
.stApp [data-testid="stSidebar"],
.stApp [data-testid="stBottom"],
.stApp [data-testid="stStatusWidget"] {
    position: relative;
    z-index: 2;
}

/* Add a gentle travelling glass highlight to the natural gaps/dividers. */
.stApp hr {
    position: relative;
    overflow: hidden;
    border: 0 !important;
    height: 1px !important;
    opacity: .78;
    background: linear-gradient(
      90deg,
      transparent,
      rgba(255,255,255,.84) 22%,
      rgba(113,190,255,.55) 48%,
      rgba(255,255,255,.92) 66%,
      transparent
    ) !important;
    background-size: 220% 100% !important;
    animation: sp-divider-sheen 14s linear infinite;
}

/* Keep visual motion light: no animated blur, filters, or box-shadows. */
@keyframes sp-orbs-float {
  0%   { transform: translate3d(-1.2%,1.0%,0) scale(1); }
  50%  { transform: translate3d(1.0%,-.7%,0) scale(1.015); }
  100% { transform: translate3d(-.4%,-1.2%,0) scale(1.025); }
}
@keyframes sp-orbital-drift {
  from { transform: translate3d(0,0,0) rotate(-7deg); }
  to   { transform: translate3d(0,0,0) rotate(353deg); }
}
@keyframes sp-liquid-flow {
  0%   { transform: translate3d(-2%,0,0) rotate(-4deg) scale(1.02); }
  50%  { transform: translate3d(1.2%,-.8%,0) rotate(-1deg) scale(1.04); }
  100% { transform: translate3d(-.6%,.7%,0) rotate(2deg) scale(1.02); }
}
@keyframes sp-energy-breathe {
  0%   { transform: translate3d(0,8px,0) scale(.96) rotate(-5deg); opacity:.19; }
  50%  { transform: translate3d(-12px,-10px,0) scale(1.015) rotate(2deg); opacity:.29; }
  100% { transform: translate3d(4px,5px,0) scale(1.04) rotate(7deg); opacity:.23; }
}
@keyframes sp-divider-sheen {
  from { background-position: 110% 50%; }
  to   { background-position: -120% 50%; }
}

/* Smaller screens: keep the shapes subtle and within the viewport. */
@media (max-width: 768px) {
  .stApp [data-testid="stAppViewContainer"]::before { opacity:.31; }
  .stApp [data-testid="stAppViewContainer"]::after { opacity:.18; }
  .stApp [data-testid="stMain"]::before { opacity:.12; }
  .stApp [data-testid="stMain"]::after {
    width:260px; height:260px; min-width:260px; min-height:260px;
    right:-105px; top:32vh; opacity:.16;
  }
}
@media (max-width: 480px) {
  .stApp [data-testid="stAppViewContainer"]::before { opacity:.24; }
  .stApp [data-testid="stAppViewContainer"]::after { opacity:.13; }
  .stApp [data-testid="stMain"]::before { opacity:.09; }
}

/* Reduced-motion mode slows the ambient movement; it does not erase it. */
@media (prefers-reduced-motion: reduce) {
  .stApp [data-testid="stAppViewContainer"]::before { animation-duration:50s !important; opacity:.20 !important; }
  .stApp [data-testid="stAppViewContainer"]::after { animation-duration:75s !important; opacity:.14 !important; }
  .stApp [data-testid="stMain"]::before { animation-duration:55s !important; opacity:.10 !important; }
  .stApp [data-testid="stMain"]::after { animation-duration:32s !important; opacity:.15 !important; }
  .stApp hr { animation-duration:24s !important; }
}
</style>
""", unsafe_allow_html=True)




    # DRIFT-inspired forest-glass visual skin — UI-only override.
    st.markdown(r"""<style>
:root{--sp-bg:#070b08;--sp-panel:rgba(18,29,19,.68);--sp-panel-strong:rgba(21,35,22,.84);--sp-border:rgba(205,255,174,.19);--sp-lime:#c8ff83;--sp-lime-soft:#a9d979;--sp-text:#edf4e9;--sp-muted:#aab9a2}
.stApp{background:radial-gradient(ellipse at 78% 10%,rgba(102,151,63,.17),transparent 34%),radial-gradient(ellipse at 12% 38%,rgba(73,119,58,.13),transparent 36%),linear-gradient(135deg,#060906 0%,#0b120c 48%,#080d09 100%)!important;color:var(--sp-text)!important;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif!important}
.stApp [data-testid="stAppViewContainer"],.stApp [data-testid="stMain"],.stApp [data-testid="stMainBlockContainer"],.stApp .block-container{background:transparent!important}
.stApp .block-container{max-width:1500px;padding-top:1.4rem;padding-bottom:4rem}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp h6,.stApp [data-testid="stMarkdownContainer"] h1,.stApp [data-testid="stMarkdownContainer"] h2,.stApp [data-testid="stMarkdownContainer"] h3{color:#f0f6eb!important;letter-spacing:-.035em!important}
.stApp p,.stApp li,.stApp label,.stApp [data-testid="stCaptionContainer"],.stApp [data-testid="stMarkdownContainer"]{color:#c0cdb9}
.stApp [data-testid="stCaptionContainer"]{color:#9eaf96!important}
.stApp a{color:#c8ff83!important}
section[data-testid="stSidebar"]{background:rgba(9,16,10,.88)!important;border-right:1px solid rgba(205,255,174,.15)!important;backdrop-filter:blur(30px) saturate(145%)!important;-webkit-backdrop-filter:blur(30px) saturate(145%)!important;box-shadow:12px 0 45px rgba(0,0,0,.22)!important}
section[data-testid="stSidebar"]>div{background:transparent!important}
section[data-testid="stSidebar"] h1,section[data-testid="stSidebar"] h2,section[data-testid="stSidebar"] h3,section[data-testid="stSidebar"] p,section[data-testid="stSidebar"] label,section[data-testid="stSidebar"] .stCaption{color:#e8f1e2!important}
.stApp [data-testid="stVerticalBlockBorderWrapper"],.stApp [data-testid="stExpander"],.stApp [data-testid="stForm"],.stApp [data-testid="stPopover"]>div{background:linear-gradient(145deg,rgba(255,255,255,.075),rgba(255,255,255,.025))!important;border:1px solid var(--sp-border)!important;border-radius:22px!important;backdrop-filter:blur(24px) saturate(145%)!important;-webkit-backdrop-filter:blur(24px) saturate(145%)!important;box-shadow:0 18px 48px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.08)!important}
.stApp [data-testid="stMetric"]{background:linear-gradient(145deg,rgba(255,255,255,.09),rgba(255,255,255,.025))!important;border:1px solid rgba(205,255,174,.20)!important;border-radius:20px!important;backdrop-filter:blur(24px)!important;box-shadow:0 15px 38px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.10)!important}
.stApp [data-testid="stMetricLabel"],.stApp [data-testid="stMetricLabel"] *{color:#aebda5!important}.stApp [data-testid="stMetricValue"],.stApp [data-testid="stMetricValue"] *{color:#eaffdf!important}
.stApp input,.stApp textarea,.stApp [data-baseweb="input"]>div,.stApp [data-baseweb="textarea"]>div,.stApp [data-baseweb="select"]>div,.stApp [data-testid="stDateInput"] input,.stApp [data-testid="stTimeInput"] input{background:rgba(7,14,8,.72)!important;color:#edf5e9!important;border:1px solid rgba(205,255,174,.22)!important;border-radius:13px!important;box-shadow:inset 0 1px 4px rgba(0,0,0,.22)!important}
.stApp input::placeholder,.stApp textarea::placeholder{color:#81917a!important}
.stApp [data-baseweb="select"] span,.stApp [data-baseweb="select"] input{color:#edf5e9!important}
.stApp [data-baseweb="popover"],.stApp [role="listbox"],.stApp [data-baseweb="menu"]{background:#101a11!important;border:1px solid rgba(205,255,174,.2)!important;color:#edf5e9!important}
.stApp [role="option"]{color:#edf5e9!important}.stApp [role="option"]:hover{background:rgba(200,255,131,.12)!important}
.stApp button[kind="primary"],.stApp [data-testid="stBaseButton-primary"]{background:linear-gradient(135deg,#d8ffad,#a9e46b)!important;color:#15210f!important;border:1px solid rgba(229,255,207,.7)!important;border-radius:999px!important;font-weight:750!important;box-shadow:0 8px 24px rgba(159,220,96,.16)!important;transition:transform .22s ease,box-shadow .22s ease!important}
.stApp button[kind="primary"] *, .stApp [data-testid="stBaseButton-primary"] *{color:#15210f!important}
.stApp button[kind="primary"]:hover,.stApp [data-testid="stBaseButton-primary"]:hover{transform:translateY(-2px)!important;box-shadow:0 13px 30px rgba(159,220,96,.25)!important}
.stApp button[kind="secondary"],.stApp [data-testid="stBaseButton-secondary"]{background:rgba(255,255,255,.055)!important;color:#e6f0df!important;border:1px solid rgba(205,255,174,.22)!important;border-radius:999px!important}
.stApp button[kind="secondary"] *, .stApp [data-testid="stBaseButton-secondary"] *{color:#e6f0df!important}
.stApp [data-testid="stTabs"] [role="tab"]{color:#9eaf96!important}.stApp [data-testid="stTabs"] [role="tab"][aria-selected="true"]{color:#d7ffad!important;border-bottom-color:#c8ff83!important}
.stApp [data-testid="stDataFrame"],.stApp [data-testid="stTable"],.stApp [data-testid="stPlotlyChart"],.stApp [data-testid="stVegaLiteChart"]{border:1px solid rgba(205,255,174,.15)!important;border-radius:18px!important;overflow:hidden!important}
.stApp [data-testid="stAlert"]{background:rgba(200,255,131,.07)!important;border:1px solid rgba(200,255,131,.20)!important;border-radius:16px!important;color:#e8f4df!important}
.stApp hr{border-color:rgba(205,255,174,.15)!important;background:linear-gradient(90deg,transparent,rgba(200,255,131,.55),rgba(255,255,255,.18),transparent)!important;opacity:.8!important}
.stApp [data-testid="stProgressBar"]>div>div{background:#c8ff83!important}
.stApp [data-testid="stSlider"] [role="slider"]{background:#c8ff83!important;border-color:#e7ffd2!important}
.stApp [data-testid="stCheckbox"] label,.stApp [data-testid="stRadio"] label{color:#dce8d5!important}
.stApp [data-testid="stDownloadButton"] button,.stApp [data-testid="stLinkButton"] a{border-radius:999px!important}
.stApp [data-testid="stHeader"]{background:rgba(7,11,8,.35)!important}
.stApp [data-testid="stToolbar"]{background:rgba(7,11,8,.35)!important}
@media(max-width:768px){.stApp .block-container{padding-left:1rem;padding-right:1rem;padding-top:1rem}.stApp [data-testid="stMetric"]{padding:14px!important}}
@media(prefers-reduced-motion:reduce){.stApp *{scroll-behavior:auto!important;transition-duration:.01ms!important}}
</style>""",unsafe_allow_html=True)

    # DRIFT-style pointer-responsive glass motion (UI only; no model/backend changes)
    st.markdown('\n<style>\n/* DRIFT-inspired dark glass UI — visual-only override */\n:root{\n --sp-bg:#070b08; --sp-panel:rgba(17,28,18,.60);\n --sp-border:rgba(206,255,177,.20); --sp-lime:#c4ff69;\n --sp-ink:#edf4e7; --sp-muted:#aab5a2;\n}\n.stApp{\n background:\n  radial-gradient(ellipse at 50% calc(18% + var(--sp-pointer-y,0px)*.08),rgba(108,159,55,.20),transparent 48%),\n  radial-gradient(ellipse at calc(12% + var(--sp-pointer-x,0px)*.06) 78%,rgba(51,100,57,.16),transparent 40%),\n  linear-gradient(145deg,#070b08,#101910 52%,#070b08)!important;\n color:var(--sp-ink)!important;\n}\n.stApp, .stApp p, .stApp label, .stApp span, .stApp div{ color:inherit; }\n.block-container{position:relative;z-index:1;max-width:1440px!important;padding-top:2rem!important}\nh1,h2,h3,h4,[data-testid="stMarkdownContainer"] h1,[data-testid="stMarkdownContainer"] h2{\n color:#eff5e9!important; letter-spacing:-.045em!important; font-weight:400!important;\n}\np,.stCaption{color:var(--sp-muted)!important}\nsection[data-testid="stSidebar"]{\n background:rgba(9,16,11,.76)!important;\n border-right:1px solid var(--sp-border)!important;\n backdrop-filter:blur(28px) saturate(145%)!important;\n}\nsection[data-testid="stSidebar"] *{color:#e6eddf!important}\n.stApp [data-testid="stVerticalBlockBorderWrapper"],\n.stApp [data-testid="stExpander"],\n.stApp [data-testid="stDataFrame"],\n.stApp [data-testid="stTable"],\n.stApp [data-testid="stMetric"],\n.stApp [data-testid="stForm"]{\n background:linear-gradient(135deg,rgba(255,255,255,.075),rgba(255,255,255,.018))!important;\n border:1px solid var(--sp-border)!important;\n border-radius:20px!important;\n backdrop-filter:blur(22px) saturate(145%)!important;\n box-shadow:0 18px 60px rgba(0,0,0,.22),inset 0 1px 0 rgba(255,255,255,.07)!important;\n}\n.stApp [data-testid="stVerticalBlockBorderWrapper"]{\n transform:perspective(1100px) rotateX(calc(var(--sp-tilt-y,0deg)*.18)) rotateY(calc(var(--sp-tilt-x,0deg)*.18));\n transition:transform .35s cubic-bezier(.2,.7,.2,1),border-color .3s,background .3s;\n}\n.stApp [data-testid="stVerticalBlockBorderWrapper"]:hover{\n border-color:rgba(196,255,105,.42)!important;\n}\n.stApp [data-testid="stMetricValue"]{color:var(--sp-lime)!important}\n.stApp button[kind="primary"],.stApp button[kind="secondary"]{\n border-radius:999px!important; transition:transform .22s,box-shadow .22s,background .22s!important;\n}\n.stApp button[kind="primary"]{\n background:var(--sp-lime)!important;color:#17210e!important;border:1px solid rgba(225,255,196,.8)!important;\n box-shadow:0 8px 28px rgba(160,230,83,.16)!important;\n}\n.stApp button:hover{transform:translateY(-2px)!important;box-shadow:0 10px 30px rgba(169,230,110,.15)!important}\n.stApp input,.stApp textarea,[data-baseweb="select"]>div{\n background:rgba(255,255,255,.055)!important;color:#f0f5eb!important;\n border:1px solid rgba(205,245,183,.22)!important;border-radius:13px!important;\n}\n.stApp [data-baseweb="select"] *{color:#eef4e8!important}\n.stApp hr{border-color:rgba(210,245,190,.15)!important}\n.stApp a{color:var(--sp-lime)!important}\n.stApp [data-testid="stAppViewContainer"]{overflow-x:hidden}\n@media(hover:hover) and (pointer:fine){\n .stApp [data-testid="stVerticalBlockBorderWrapper"]:hover{\n  transform:perspective(1100px) rotateX(var(--sp-tilt-y,0deg)) rotateY(var(--sp-tilt-x,0deg)) translateY(-3px);\n }\n}\n@media(prefers-reduced-motion:reduce){\n .stApp *, .stApp *::before,.stApp *::after{transition:none!important;animation:none!important;transform:none!important}\n}\n</style>\n', unsafe_allow_html=True)
    st.components.v1.html("\n<script>\n(function(){\n try{\n  const d=window.parent.document, w=window.parent;\n  if(w.__smartPropertyDriftMotionInstalled) return;\n  w.__smartPropertyDriftMotionInstalled=true;\n  const root=d.documentElement;\n  let raf=0, px=0, py=0;\n  function move(e){\n    const x=(e.clientX/w.innerWidth-.5), y=(e.clientY/w.innerHeight-.5);\n    px=x; py=y;\n    if(raf) return;\n    raf=w.requestAnimationFrame(()=>{\n      root.style.setProperty('--sp-pointer-x',(px*100).toFixed(1)+'px');\n      root.style.setProperty('--sp-pointer-y',(py*100).toFixed(1)+'px');\n      root.style.setProperty('--sp-tilt-x',(px*5).toFixed(2)+'deg');\n      root.style.setProperty('--sp-tilt-y',(-py*5).toFixed(2)+'deg');\n      raf=0;\n    });\n  }\n  d.addEventListener('pointermove',move,{passive:true});\n  d.addEventListener('pointerleave',()=> {\n    root.style.setProperty('--sp-tilt-x','0deg');\n    root.style.setProperty('--sp-tilt-y','0deg');\n  },{passive:true});\n  // Touch drag creates a subtle parallax response on mobile too.\n  d.addEventListener('touchmove',e=>{\n    if(!e.touches || !e.touches[0]) return;\n    move({clientX:e.touches[0].clientX,clientY:e.touches[0].clientY});\n  },{passive:true});\n }catch(e){}\n})();\n</script>\n", height=0, scrolling=False)


# Final full-site blue-silver skin. This intentionally loads last so the
# old forest/emerald overrides above cannot recolor any dashboard component.
_sp_skin = Path(__file__).with_name("landing-blue.css")
if _sp_skin.is_file():
    st.markdown("<style>" + _sp_skin.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)
