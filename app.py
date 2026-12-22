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


# Smooth, seamless announcement ticker inspired by the reference header.
st.markdown("""
<div class="sp-announcement-bar" role="region" aria-label="SmartProperty AI announcements">
  <div class="sp-announcement-track">
    <div class="sp-announcement-group">
      <span class="sp-announcement-item">AI-POWERED PROPERTY DISCOVERY <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">SMART BUDGET MATCHING <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">VOICE-ENABLED PROPERTY SEARCH <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">EXPLORE HOMES WITH SMARTPROPERTY AI <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">YOUR NEXT PROPERTY STARTS HERE <b class="sp-announcement-dot">•</b></span>
    </div>
    <div class="sp-announcement-group" aria-hidden="true">
      <span class="sp-announcement-item">AI-POWERED PROPERTY DISCOVERY <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">SMART BUDGET MATCHING <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">VOICE-ENABLED PROPERTY SEARCH <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">EXPLORE HOMES WITH SMARTPROPERTY AI <b class="sp-announcement-dot">•</b></span>
      <span class="sp-announcement-item">YOUR NEXT PROPERTY STARTS HERE <b class="sp-announcement-dot">•</b></span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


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




st.components.v1.html(r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}
html,body{margin:0;background:transparent;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#f4f7ef}
.sp-wood-hero{position:relative;isolation:isolate;min-height:620px;margin:4px 0 28px;padding:22px 24px 18px;overflow:hidden;border:1px solid rgba(208,239,188,.22);border-radius:30px;background:radial-gradient(ellipse at 78% 46%,rgba(101,151,73,.23),transparent 38%),linear-gradient(125deg,#090f0b 0%,#142016 55%,#09100b 100%);box-shadow:0 28px 76px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.10)}
.sp-wood-hero:before{content:"";position:absolute;inset:0;z-index:-1;opacity:.20;pointer-events:none;background:radial-gradient(ellipse at 85% 20%,rgba(199,238,161,.18),transparent 34%),linear-gradient(rgba(220,255,204,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(220,255,204,.06) 1px,transparent 1px);background-size:auto,54px 54px,54px 54px;mask-image:linear-gradient(90deg,transparent,#000 65%)}
.sp-wood-hero:after{content:"";position:absolute;inset:0;z-index:5;pointer-events:none;border-radius:inherit;background:linear-gradient(112deg,transparent 18%,rgba(255,255,255,.055) 48%,transparent 72%);transform:translateX(-120%);animation:spWoodSheen 12s ease-in-out infinite}
.sp-wood-nav{position:relative;z-index:6;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:14px 18px;border:1px solid rgba(230,255,220,.19);border-radius:19px;background:rgba(27,43,29,.56);backdrop-filter:blur(28px) saturate(160%);-webkit-backdrop-filter:blur(28px) saturate(160%);box-shadow:inset 0 1px 0 rgba(255,255,255,.13),0 12px 30px rgba(0,0,0,.12)}
.sp-wood-brand{font-size:14px;font-weight:800;letter-spacing:.13em;color:#f1f6ed}
.sp-wood-brand small{display:block;margin-top:5px;color:#aebfa6;font-size:8px;font-weight:600;letter-spacing:.25em}
.sp-wood-links{display:flex;gap:clamp(12px,2.4vw,30px);align-items:center;flex-wrap:wrap}
.sp-wood-links a{color:#d8e5d2;text-decoration:none;font-size:10px;font-weight:650;letter-spacing:.10em;transition:color .2s,transform .2s}
.sp-wood-links a:hover{color:#c8ff91;transform:translateY(-1px)}
.sp-wood-layout{position:relative;display:grid;grid-template-columns:.88fr 1.12fr;gap:clamp(20px,3vw,46px);align-items:center;min-height:500px;padding:38px 18px 18px}
.sp-wood-copy{position:relative;z-index:3;max-width:610px;padding:8px 0 22px}
.sp-wood-kicker{display:flex;align-items:center;gap:10px;margin:0 0 22px;color:#c5f28f;font-size:10px;font-weight:800;letter-spacing:.24em;text-transform:uppercase}
.sp-wood-kicker:before{content:"";width:8px;height:8px;border-radius:50%;background:#c8ff83;box-shadow:0 0 17px #b5f27a}
.sp-wood-title{margin:0;color:#f4f6f0;font-size:clamp(42px,5.3vw,76px);font-weight:360;line-height:.99;letter-spacing:-.065em;text-transform:uppercase}
.sp-wood-title span{display:block;color:#9eb097;font-weight:330}
.sp-wood-desc{max-width:470px;margin:25px 0 0;color:#c0cbb9;font-size:14px;line-height:1.85}
.sp-wood-actions{display:flex;align-items:center;gap:17px;flex-wrap:wrap;margin-top:30px}
.sp-wood-cta{display:inline-flex;align-items:center;gap:22px;padding:15px 21px;border-radius:999px;background:linear-gradient(135deg,#d9ffad,#aee66c);color:#14200f;text-decoration:none;font-size:10px;font-weight:850;letter-spacing:.12em;box-shadow:0 12px 30px rgba(157,220,91,.19);transition:transform .25s,box-shadow .25s}
.sp-wood-cta:hover{transform:translateY(-3px);box-shadow:0 17px 38px rgba(157,220,91,.29)}
.sp-wood-note{color:#9eaf96;font-size:9px;letter-spacing:.16em}
.sp-wood-visual{position:relative;min-width:0;min-height:400px;display:flex;align-items:center;justify-content:center;perspective:1000px}
.sp-wood-photo-wrap{position:relative;width:100%;height:390px;overflow:hidden;border-radius:5px 24px 5px 24px;border:1px solid rgba(222,255,209,.24);background:#17251a;box-shadow:0 28px 65px rgba(0,0,0,.40),0 0 0 8px rgba(255,255,255,.025);transform:rotateY(-3deg);transition:transform .35s ease,box-shadow .35s ease}
.sp-wood-photo-wrap:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,16,9,.12),transparent 42%),linear-gradient(0deg,rgba(5,13,7,.35),transparent 46%);pointer-events:none}
.sp-wood-photo{width:100%;height:100%;object-fit:cover;object-position:center 53%;display:block;filter:saturate(.88) contrast(1.04)}
.sp-wood-visual:hover .sp-wood-photo-wrap{transform:rotateY(0deg) translateY(-4px);box-shadow:0 34px 72px rgba(0,0,0,.46),0 0 30px rgba(163,220,119,.10)}
.sp-wood-glass-menu{position:absolute;z-index:4;right:22px;bottom:22px;width:min(245px,54%);padding:13px;border:1px solid rgba(255,255,255,.47);border-radius:23px;background:linear-gradient(145deg,rgba(255,255,255,.28),rgba(225,242,226,.10));backdrop-filter:blur(25px) saturate(155%);-webkit-backdrop-filter:blur(25px) saturate(155%);box-shadow:0 18px 45px rgba(0,0,0,.27),inset 0 1px 0 rgba(255,255,255,.65)}
.sp-wood-glass-menu a{display:flex;align-items:center;gap:11px;padding:12px 13px;margin:2px 0;border:1px solid transparent;border-radius:15px;color:#f6fbf2;text-decoration:none;font-size:12px;font-weight:550;text-shadow:0 1px 5px rgba(0,0,0,.22);transition:background .2s,border-color .2s,transform .2s}
.sp-wood-glass-menu a:first-child{background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.38);box-shadow:inset 0 1px 0 rgba(255,255,255,.32)}
.sp-wood-glass-menu a:hover{background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.32);transform:translateX(3px)}
.sp-wood-glass-menu .sp-ico{width:18px;text-align:center;font-size:15px}
.sp-wood-caption{position:absolute;left:2px;bottom:0;color:#a9b89f;font-size:9px;letter-spacing:.20em;text-transform:uppercase}
.sp-wood-caption b{color:#c8ff83;font-weight:600}
.sp-wood-footer{display:flex;justify-content:space-between;gap:12px;margin:0 14px;padding:15px 7px 1px;border-top:1px solid rgba(223,255,208,.14);color:#92a38a;font-size:9px;letter-spacing:.16em}
.sp-wood-footer strong{color:#d5f6b5;font-weight:600}
@keyframes spWoodSheen{0%,68%,100%{transform:translateX(-120%);opacity:.15}84%{transform:translateX(120%);opacity:.8}}
@media(max-width:850px){.sp-wood-hero{min-height:unset}.sp-wood-layout{grid-template-columns:1fr;gap:14px;padding:35px 12px 18px}.sp-wood-copy{max-width:680px;padding-bottom:4px}.sp-wood-title{font-size:clamp(42px,8vw,68px)}.sp-wood-visual{min-height:330px}.sp-wood-photo-wrap{height:330px;transform:none}}
@media(max-width:560px){.sp-wood-hero{padding:12px;border-radius:23px}.sp-wood-nav{align-items:flex-start;padding:12px;gap:12px;flex-direction:column}.sp-wood-links{gap:12px}.sp-wood-links a{font-size:9px}.sp-wood-layout{padding:30px 5px 14px}.sp-wood-title{font-size:clamp(38px,11vw,56px)}.sp-wood-desc{font-size:12px;margin-top:18px}.sp-wood-photo-wrap{height:270px;border-radius:5px 20px 5px 20px}.sp-wood-visual{min-height:300px}.sp-wood-glass-menu{right:10px;bottom:24px;width:190px;padding:8px;border-radius:18px}.sp-wood-glass-menu a{padding:9px;font-size:11px}.sp-wood-footer{font-size:7px;letter-spacing:.09em;margin:0 3px}}
@media(prefers-reduced-motion:reduce){.sp-wood-hero:after{animation:none}.sp-wood-cta,.sp-wood-photo-wrap,.sp-wood-glass-menu a{transition:none}}
</style>
</head>
<body>
<section class="sp-wood-hero" id="sp-hero">
 <nav class="sp-wood-nav">
  <div class="sp-wood-brand">SMARTPROPERTY AI<small>REAL ESTATE INTELLIGENCE</small></div>
  <div class="sp-wood-links"><a href="#live-properties" target="_parent">PROPERTIES</a><a href="#ai-insights" target="_parent">AI INSIGHTS</a><a href="#affordability" target="_parent">AFFORDABILITY</a></div>
 </nav>
 <div class="sp-wood-layout">
  <div class="sp-wood-copy">
   <p class="sp-wood-kicker">Discover · Analyse · Invest</p>
   <h1 class="sp-wood-title">A place to<br>call home.<span>A future to<br>invest in.</span></h1>
   <p class="sp-wood-desc">Find thoughtfully selected homes across India, understand their true value and discover the right opportunity with intelligent property insights.</p>
   <div class="sp-wood-actions"><a class="sp-wood-cta" href="#live-properties" target="_parent">EXPLORE PROPERTIES <span>↗</span></a><span class="sp-wood-note">INTELLIGENCE, WITH A HUMAN TOUCH</span></div>
  </div>
  <div class="sp-wood-visual" id="sp-wood-visual">
   <div class="sp-wood-photo-wrap"><img class="sp-wood-photo" src="data:image/jpeg;base64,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" alt="Modern architectural home surrounded by a lush forest"></div>
   <div class="sp-wood-glass-menu" aria-label="Quick navigation">
    <a href="#live-properties" target="_parent"><span class="sp-ico">⌂</span>Property Search</a>
    <a href="#ai-insights" target="_parent"><span class="sp-ico">⌕</span>AI Insights</a>
    <a href="#affordability" target="_parent"><span class="sp-ico">▥</span>Affordability</a>
   </div>
   <div class="sp-wood-caption"><b>✦</b> Designed around better living</div>
  </div>
 </div>
 <div class="sp-wood-footer"><span>01 / <strong>DISCOVER</strong></span><span>02 / ANALYSE</span><span>03 / INVEST WITH CONFIDENCE</span><span>INDIA · IN</span></div>
</section>
</body></html>
""", height=690, scrolling=False)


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
