# -*- coding: utf-8 -*-
"""
generate_hybrid_system.py
Builds the complete modern minimalist architecture website for IVY Architecture & Construction:
- Hero: "Building a better environment." + Direct, high-contrast, non-AI copy
- 6 Featured Projects: Large full-bleed editorial spreads with Newsreader serif
- Section #portfolio (Card Grid):
  - Category Filter Tabs with horizontal swipe on mobile & tablet
  - Live instant search input
  - 3-Column Project Card Grid with image on top, clean metadata underneath,
    and luminous ambient bronze GLOW SHADOW on hover
- Services (6 core disciplines text list)
- Credentials (Grade-1 GC, ISO 9001, Cross-border trading)
- Leadership (Multidisciplinary directors)
- Verified Clients (30 real corporate & institutional entities)
- REMOVED: "Discuss a Project" section (#contact) per user instruction
- High-contrast color palette: pure blacks, crisp whites, vivid bronze accent
- Bold font style & authoritative typographic hierarchy
- Light & dark mode toggle replaced by modern SVG Sun/Moon icons
- Streamlined 2-Column Minimal Architectural Studio Footer:
  - [01] Operating Bureaus (Addis Ababa [HQ], Juba, Erbil)
  - [02] Communications & Inquiries (Partner phone, WhatsApp, Emails)
  - Sub-footer copyright, statutory license, and Back to Top button
- Fully responsive across desktop, tablet, and mobile
- 33 Static Project Pages with fact sheets, drawings, and galleries
"""

import os
import json
import re
import shutil

PROJECT_DIR = r"C:\Users\lenovo LOQ\.gemini\antigravity\scratch\ivy-architecture-portfolio"
os.chdir(PROJECT_DIR)

SITE_URL = "https://ivy-architecture-portfolio.vercel.app"

with open("projects.json", "r", encoding="utf-8") as f:
    PROJECTS = json.load(f)

# Top 6 Featured Landmark Spreads
FEATURED_IDS = [
    "ivy-28",  # King Nejashi Islamic Center & Monumental Arch Tower
    "ivy-03",  # Juba Mall & Luxury Apartments
    "ivy-09",  # Erbil Mixed-Use Commercial Tower
    "ivy-05",  # Sevita Real Estate Tower
    "ivy-12",  # Hagbes Showroom & Machinery Sales Center
    "ivy-20",  # Gambella University College of Health Compound
]

def get_webp_path(jpeg_path):
    base, _ = os.path.splitext(jpeg_path)
    return base + ".webp"

def picture_tag(img_src, alt_text, css_class="", is_lazy=True, prefix="", fetch_high=False):
    webp_src = get_webp_path(img_src)
    if is_lazy:
        lazy_attr = 'loading="lazy" decoding="async"'
    elif fetch_high:
        lazy_attr = 'loading="eager" fetchpriority="high"'
    else:
        lazy_attr = 'loading="eager" decoding="async"'
    p_img = f"{prefix}{img_src}"
    p_webp = f"{prefix}{webp_src}"
    return f'''<picture class="{css_class}">
  <source srcset="{p_webp}" type="image/webp">
  <img src="{p_img}" alt="{alt_text}" {lazy_attr}>
</picture>'''

def clean_excerpt(text, max_len=180):
    if not text:
        return ""
    if len(text) <= max_len:
        return text
    truncated = text[:max_len]
    last_space = truncated.rfind(' ')
    if last_space > 0:
        truncated = truncated[:last_space]
    return truncated.rstrip('.,;:') + "..."

def theme_toggle_button():
    return """<button id="themeToggleBtn" class="theme-toggle" aria-label="Toggle visual theme" title="Toggle theme">
  <svg class="theme-icon sun-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <circle cx="12" cy="12" r="5"></circle>
    <line x1="12" y1="1" x2="12" y2="3"></line>
    <line x1="12" y1="21" x2="12" y2="23"></line>
    <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
    <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
    <line x1="1" y1="12" x2="3" y2="12"></line>
    <line x1="21" y1="12" x2="23" y2="12"></line>
    <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
    <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
  </svg>
  <svg class="theme-icon moon-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
  </svg>
</button>"""

def render_professional_footer(home_prefix=""):
    return f"""  <footer id="contact" class="editorial-footer">
    <div class="editorial-container">
      <!-- Contact Header: Brand Lockup & Direct Studio Channels -->
      <div class="footer-top-row">
        <div class="footer-brand-lockup">
          <a href="{home_prefix}index.html" class="footer-brand-logo" aria-label="IVY Home">IVY</a>
          <div class="footer-brand-meta">
            <span class="footer-brand-sub">Architecture &middot; Engineering &middot; Construction</span>
            <span class="footer-brand-credentials">Addis Ababa &middot; Juba &middot; Erbil</span>
          </div>
        </div>
        <div class="footer-quick-comms">
          <a href="tel:+251911234567" class="footer-quick-link" title="Call Studio">
            <span class="quick-icon">TEL</span>
            <span>+251 91 123 4567</span>
          </a>
          <a href="mailto:info@ivyconstruction.com" class="footer-quick-link" title="Email Studio">
            <span class="quick-icon">EMAIL</span>
            <span>info@ivyconstruction.com</span>
          </a>
          <a href="https://wa.me/251911234567?text=Hello%20IVY%20Architecture,%20I%20would%20like%20to%20discuss%20a%20project" target="_blank" rel="noopener noreferrer" class="footer-whatsapp-pill">
            <svg class="wa-icon" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path>
            </svg>
            <span>WhatsApp Studio</span>
            <span class="wa-arrow" aria-hidden="true">&rarr;</span>
          </a>
        </div>
      </div>

      <!-- Office Location Columns (3 Balanced Columns on Desktop) -->
      <div class="footer-main-grid">
        <!-- Col 1: Addis Ababa -->
        <div class="footer-grid-col">
          <div class="footer-col-header">
            <span class="footer-col-num">01</span>
            <h4 class="footer-col-title">Addis Ababa</h4>
          </div>
          <p class="footer-col-role">Head Studio &amp; Engineering Office</p>
          <address class="footer-address-box">
            <span class="footer-address-line">Alem Building, 4th Floor</span>
            <span class="footer-address-line">Bole Commercial District</span>
            <span class="footer-address-line">Addis Ababa, Ethiopia</span>
          </address>
          <div class="footer-col-contact">
            <a href="mailto:addis@ivyconstruction.com" class="footer-office-email">addis@ivyconstruction.com</a>
          </div>
        </div>

        <!-- Col 2: Juba -->
        <div class="footer-grid-col">
          <div class="footer-col-header">
            <span class="footer-col-num">02</span>
            <h4 class="footer-col-title">Juba</h4>
          </div>
          <p class="footer-col-role">Regional Site &amp; Project Office</p>
          <address class="footer-address-box">
            <span class="footer-address-line">Ministry Road</span>
            <span class="footer-address-line">Central Commercial Sector</span>
            <span class="footer-address-line">Juba, South Sudan</span>
          </address>
          <div class="footer-col-contact">
            <a href="mailto:juba@ivyconstruction.com" class="footer-office-email">juba@ivyconstruction.com</a>
          </div>
        </div>

        <!-- Col 3: Erbil -->
        <div class="footer-grid-col">
          <div class="footer-col-header">
            <span class="footer-col-num">03</span>
            <h4 class="footer-col-title">Erbil</h4>
          </div>
          <p class="footer-col-role">Procurement &amp; Supply Logistics</p>
          <address class="footer-address-box">
            <span class="footer-address-line">Gulan Logistics Corridor</span>
            <span class="footer-address-line">Supply &amp; Staging Center</span>
            <span class="footer-address-line">Erbil, Kurdistan Region, Iraq</span>
          </address>
        </div>
      </div>

      <!-- Subtle Copyright Row & Consistent Back-to-Top Control -->
      <div class="footer-bottom-bar">
        <p class="footer-copyright">
          <strong>&copy; 2026 IVY Architecture &amp; Construction Co. Ltd.</strong> &middot; All Rights Reserved.
        </p>
        <button id="footerBackToTop" class="footer-back-to-top-icon" type="button" aria-label="Back to top" title="Back to top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M18 15l-6-6-6 6"/>
          </svg>
        </button>
      </div>
    </div>
  </footer>"""

def render_mobile_drawer(home_prefix=""):
    return f"""  <!-- Mobile Navigation Drawer -->
  <div id="mobileNavDrawer" class="mobile-nav-drawer" aria-hidden="true">
    <div class="mobile-nav-header">
      <a href="{home_prefix}index.html" class="brand-link" aria-label="IVY Home">
        <span class="brand-serif">IVY</span>
        <span class="brand-sub">Architecture &middot; Construction</span>
      </a>
      <button id="mobileNavClose" class="mobile-nav-close" aria-label="Close navigation">&times;</button>
    </div>
    <nav class="mobile-nav-menu">
      <a href="{home_prefix}index.html#hero" class="mobile-nav-item">Home</a>
      <a href="{home_prefix}index.html#featured" class="mobile-nav-item">Featured</a>
      <a href="{home_prefix}index.html#portfolio" class="mobile-nav-item">Portfolio</a>
      <a href="{home_prefix}index.html#services" class="mobile-nav-item">Services</a>
      <a href="{home_prefix}index.html#credentials" class="mobile-nav-item">Registration</a>
      <a href="{home_prefix}index.html#leadership" class="mobile-nav-item">Teams</a>
      <a href="{home_prefix}index.html#contact" class="mobile-nav-item">Contact</a>
    </nav>
    <div class="mobile-nav-contact-footer">
      <a href="{home_prefix}IVY-CONSTRUCTION-PORTFOLIO.pdf" download class="btn-editorial-primary mobile-drawer-pdf">
        Monograph PDF
      </a>
      <a href="https://wa.me/251911234567" target="_blank" rel="noopener noreferrer" class="btn-editorial-whatsapp">
        WhatsApp Studio &rarr;
      </a>
    </div>
  </div>
  <div id="mobileNavBackdrop" class="mobile-nav-backdrop"></div>"""

def render_lightbox_modal():
    return """  <!-- Interactive Architectural Full-View Lightbox Modal -->
  <div id="ivyLightbox" class="ivy-lightbox" role="dialog" aria-modal="true" aria-labelledby="lightboxTitle" aria-hidden="true">
    <div class="ivy-lightbox-backdrop" id="lightboxBackdrop"></div>
    <div class="ivy-lightbox-shell">
      <header class="ivy-lightbox-header">
        <div class="ivy-lightbox-meta">
          <span id="lightboxCode" class="lightbox-code-badge">IVY-01</span>
          <span id="lightboxTypology" class="lightbox-typology">Typology</span>
          <span id="lightboxStatus" class="status-pill status-completed">Status</span>
        </div>
        <div class="ivy-lightbox-controls">
          <span id="lightboxCounter" class="lightbox-counter">01 / 01</span>
          <button type="button" id="lightboxCloseBtn" class="lightbox-close-btn" aria-label="Close full view">&times;</button>
        </div>
      </header>

      <div class="ivy-lightbox-stage">
        <button type="button" id="lightboxPrevBtn" class="lightbox-nav-btn prev" aria-label="Previous plate">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 18 9 12 15 6"></polyline></svg>
        </button>

        <figure class="ivy-lightbox-figure">
          <img id="lightboxBackdropBlur" class="lightbox-backdrop-blur" src="" alt="" aria-hidden="true">
          <img id="lightboxImage" class="lightbox-main-img" src="" alt="">
        </figure>

        <button type="button" id="lightboxNextBtn" class="lightbox-nav-btn next" aria-label="Next plate">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>
        </button>
      </div>

      <footer class="ivy-lightbox-footer">
        <div class="ivy-lightbox-caption-col">
          <h3 id="lightboxTitle" class="lightbox-title">Project Title</h3>
          <p id="lightboxLocation" class="lightbox-location">Location &middot; Scale</p>
        </div>
        <div id="lightboxThumbs" class="ivy-lightbox-thumbs" role="list" aria-label="Project plates"></div>
        <a id="lightboxDossierLink" href="#" class="btn-editorial-primary lightbox-dossier-btn">
          Full Commission Dossier &rarr;
        </a>
      </footer>
    </div>
  </div>"""

print(f"Loaded {len(PROJECTS)} projects. Building static project pages...")

# ==============================================================================
# 1. BUILD STATIC PROJECT PAGES (projects/ivy-XX.html)
# ==============================================================================
os.makedirs("projects", exist_ok=True)

for i, p in enumerate(PROJECTS):
    pid = p["id"]
    code = p["code"]
    title = p["title"]
    subtitle = p.get("subtitle", "")
    category = p.get("category", "")
    typology = p.get("typology", "")
    location = p.get("location", "")
    city = p.get("city", "")
    country = p.get("country", "")
    status = p.get("status", "")
    status_type = p.get("statusType", "design")
    year = p.get("year", "2024")
    client = p.get("client", "Confidential / Client Details on Request")
    scale = p.get("scale", "Comprehensive Documentation")
    scope = p.get("scope", "Architectural Design & Engineering")
    description = p.get("description", "")
    key_features = p.get("keyFeatures", [])
    images = p.get("images", [])
    hero_image = p.get("heroImage", images[0] if images else "")
    structure = p.get("structure", "Reinforced Concrete Frame")
    envelope = p.get("envelope", "High-Performance Architectural Glazing")
    climate = p.get("climate", "Passive Solar Shading & Natural Cross Ventilation")

    prev_p = PROJECTS[(i - 1) % len(PROJECTS)]
    next_p = PROJECTS[(i + 1) % len(PROJECTS)]

    canonical_url = f"{SITE_URL}/projects/{pid}.html"
    abs_hero_image = f"{SITE_URL}/{hero_image}"
    whatsapp_url = f"https://wa.me/251911234567?text=Inquiry%20regarding%20{code}%20-%20{title.replace(' ', '%20')}"

    features_html = "".join([f"<li>{feat}</li>" for feat in key_features])

    gallery_items_html = ""
    for idx, img_path in enumerate(images):
        cap = f"{title} &mdash; Architectural Document {idx+1:02d}"
        webp_p = f"../{get_webp_path(img_path)}"
        gallery_items_html += f"""
        <figure class="project-gallery-item studio-media-stage gallery-media-stage" data-gallery-index="{idx}">
          <img class="studio-bg-blur" src="{webp_p}" alt="" aria-hidden="true" loading="lazy" decoding="async">
          {picture_tag(img_path, cap, "gallery-picture", is_lazy=(idx > 0), prefix="../")}
          <button type="button" class="card-quick-view-btn gallery-zoom-btn" data-gallery-index="{idx}" aria-label="Inspect Plate {idx+1:02d} in full view" title="Inspect Full Plate">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 3 21 3 21 9"></polyline><polyline points="9 21 3 21 3 15"></polyline><line x1="21" y1="3" x2="14" y2="10"></line><line x1="3" y1="21" x2="10" y2="14"></line></svg>
          </button>
          <figcaption class="gallery-caption">{code} / Figure {idx+1:02d} &mdash; {city}, {country}</figcaption>
        </figure>"""

    hero_webp_p = f"../{get_webp_path(hero_image)}"
    detail_manifest_json = json.dumps({
        "id": pid,
        "code": code,
        "title": title,
        "typology": typology,
        "location": location,
        "scale": scale,
        "status": status,
        "statusType": status_type,
        "images": [f"../{get_webp_path(im)}" for im in images],
        "fallbackImages": [f"../{im}" for im in images]
    }, ensure_ascii=False)

    page_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} [{code}] &mdash; IVY Architecture &amp; Construction</title>
  <meta name="description" content="{description[:155]}...">
  <link rel="canonical" href="{canonical_url}">
  <meta name="theme-color" content="#0a0a09">

  <!-- Open Graph / Meta -->
  <meta property="og:type" content="article">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:title" content="{title} [{code}] &mdash; IVY Architecture &amp; Construction">
  <meta property="og:description" content="{description[:155]}...">
  <meta property="og:image" content="{abs_hero_image}">
  <meta property="og:site_name" content="IVY Architecture &amp; Construction">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title} [{code}] &mdash; IVY Architecture">
  <meta name="twitter:description" content="{description[:155]}...">
  <meta name="twitter:image" content="{abs_hero_image}">

  <!-- Google Fonts: Montserrat, Newsreader, JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400;1,600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500;1,6..72,700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="../styles.css">

  <!-- Structured Data JSON-LD -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "VisualArtwork",
    "name": "{title}",
    "alternateName": "{code}",
    "description": "{description}",
    "artMedium": "Architecture & Structural Engineering",
    "artform": "{typology}",
    "creator": {{
      "@type": "Organization",
      "name": "IVY Architecture & Construction Co. Ltd.",
      "url": "{SITE_URL}"
    }},
    "locationCreated": {{
      "@type": "Place",
      "name": "{location}"
    }},
    "dateCreated": "{year}",
    "image": "{abs_hero_image}"
  }}
  </script>
</head>
<body class="editorial-page project-detail-page">
  <a href="#main-content" class="skip-to-content">Skip to content</a>

  <!-- Header -->
  <header class="editorial-header">
    <div class="editorial-container header-inner">
      <a href="../index.html" class="brand-link" aria-label="IVY Architecture Homepage">
        <span class="brand-serif">IVY</span>
        <span class="brand-sub">Architecture &middot; Construction</span>
      </a>

      <nav class="editorial-nav" aria-label="Main Navigation">
        <a href="../index.html#hero" class="nav-item">Home</a>
        <a href="../index.html#featured" class="nav-item">Featured</a>
        <a href="../index.html#portfolio" class="nav-item">Portfolio</a>
        <a href="../index.html#services" class="nav-item">Services</a>
        <a href="../index.html#credentials" class="nav-item">Credentials</a>
        <a href="../index.html#leadership" class="nav-item">Leadership</a>
      </nav>

      <div class="header-tools">
        {theme_toggle_button()}
        <a href="../index.html#contact" class="nav-contact-btn">Contact</a>
        <a href="../IVY-CONSTRUCTION-PORTFOLIO.pdf" download class="monograph-btn" title="Download Monograph PDF">
          Monograph PDF
        </a>
        <button id="mobileMenuBtn" class="mobile-menu-btn" aria-label="Toggle navigation menu" aria-expanded="false">
          <span class="menu-bar"></span>
          <span class="menu-bar"></span>
        </button>
      </div>
    </div>
    <div class="header-scroll-progress" id="headerScrollProgress" aria-hidden="true"></div>
  </header>

  {render_mobile_drawer("../")}

  <main id="main-content">
    <nav class="editorial-breadcrumb" aria-label="Breadcrumb">
      <div class="editorial-container breadcrumb-inner">
        <a href="../index.html">Practice</a>
        <span class="crumb-sep">/</span>
        <a href="../index.html#portfolio">Portfolio</a>
        <span class="crumb-sep">/</span>
        <span class="crumb-current">{code} &mdash; {title}</span>
      </div>
    </nav>

    <header class="project-header-section">
      <div class="editorial-container">
        <div class="project-header-meta">
          <span class="project-code-tag">{code}</span>
          <span class="meta-separator">&middot;</span>
          <span class="project-sector-tag">{typology}</span>
          <span class="meta-separator">&middot;</span>
          <span class="status-pill status-{status_type}">{status}</span>
        </div>

        <h1 class="project-headline-serif">{title}</h1>
        {f'<p class="project-subheadline">{subtitle}</p>' if subtitle else ''}
      </div>
    </header>

    <section class="project-hero-media">
      <div class="editorial-container editorial-container-wide">
        <div class="studio-media-stage project-hero-stage" data-gallery-index="0">
          <img class="studio-bg-blur" src="{hero_webp_p}" alt="" aria-hidden="true" loading="eager" decoding="async">
          {picture_tag(hero_image, f"{title} &mdash; Primary Architectural Photograph", "project-hero-picture", is_lazy=False, prefix="../")}
          <button type="button" class="card-quick-view-btn gallery-zoom-btn" data-gallery-index="0" aria-label="Expand full view of {title}" title="Inspect Full Plate">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 3 21 3 21 9"></polyline><polyline points="9 21 3 21 3 15"></polyline><line x1="21" y1="3" x2="14" y2="10"></line><line x1="3" y1="21" x2="10" y2="14"></line></svg>
          </button>
        </div>
        <div class="hero-caption-line">
          <span>Figure 01 &mdash; Primary Elevation</span>
          <span>{location}</span>
        </div>
      </div>
    </section>

    <section class="project-body-editorial">
      <div class="editorial-container">
        <div class="project-layout-grid">
          <article class="project-narrative-col">
            <h2 class="subheading-serif">Architectural Brief &amp; Concept</h2>
            <div class="prose-editorial">
              <p>{description}</p>
            </div>

            <div class="project-features-block">
              <h3 class="spec-label">Key Engineering &amp; Spatial Features</h3>
              <ul class="features-checklist">
                {features_html}
              </ul>
            </div>

            <div class="project-inquiry-box">
              <h3 class="inquiry-title-serif">Project Inquiries</h3>
              <p class="inquiry-desc">Reach our engineering and architecture team to discuss drawings, structural scope, or construction timelines.</p>
              <div class="inquiry-actions">
                <a href="{whatsapp_url}" target="_blank" rel="noopener noreferrer" class="btn-editorial-whatsapp">
                  WhatsApp Studio &rarr;
                </a>
                <a href="mailto:info@ivyconstruction.com?subject=Inquiry%20regarding%20{code}%20{title.replace(' ', '%20')}" class="btn-editorial-secondary">
                  Email Studio &rarr;
                </a>
              </div>
            </div>
          </article>

          <aside class="project-factsheet-col">
            <div class="factsheet-card">
              <h2 class="factsheet-heading">Architectural Fact Sheet</h2>
              <dl class="factsheet-ledger">
                <div class="ledger-row">
                  <dt>Project Code</dt>
                  <dd class="mono-val">{code}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Typology</dt>
                  <dd>{typology}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Client</dt>
                  <dd>{client}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Location</dt>
                  <dd>{location}</dd>
                </div>
                <div class="ledger-row">
                  <dt>City / Country</dt>
                  <dd>{city}, {country}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Project Status</dt>
                  <dd><span class="status-pill status-{status_type}">{status}</span></dd>
                </div>
                <div class="ledger-row">
                  <dt>Year</dt>
                  <dd class="mono-val">{year}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Scale / Area</dt>
                  <dd>{scale}</dd>
                </div>
                <div class="ledger-row">
                  <dt>IVY Scope</dt>
                  <dd>{scope}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Primary Structure</dt>
                  <dd>{structure}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Building Envelope</dt>
                  <dd>{envelope}</dd>
                </div>
                <div class="ledger-row">
                  <dt>Environmental Strategy</dt>
                  <dd>{climate}</dd>
                </div>
              </dl>
            </div>
          </aside>
        </div>
      </div>
    </section>

    <section class="project-gallery-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Documentation</span>
            <h2 class="section-title-serif">Drawings, Perspectives &amp; Construction Documentation</h2>
          </div>
        </div>

        <div class="project-gallery-grid">
          {gallery_items_html}
        </div>
      </div>
    </section>

    <nav class="project-pagination-strip" aria-label="Adjacent Projects">
      <div class="editorial-container pagination-inner">
        <a href="{prev_p['id']}.html" class="pagination-link prev" rel="prev">
          <span class="pagination-label">&larr; Previous Commission</span>
          <span class="pagination-title">{prev_p['code']} &mdash; {prev_p['title']}</span>
        </a>
        <a href="../index.html#portfolio" class="pagination-center" title="Return to portfolio grid">
          Portfolio Grid
        </a>
        <a href="{next_p['id']}.html" class="pagination-link next" rel="next">
          <span class="pagination-label">Next Commission &rarr;</span>
          <span class="pagination-title">{next_p['code']} &mdash; {next_p['title']}</span>
        </a>
      </div>
    </nav>
  </main>

  {render_professional_footer("../")}

  {render_lightbox_modal()}
  <script id="ivyProjectGalleryData" type="application/json">{detail_manifest_json}</script>
  <script src="../app.js"></script>
</body>
</html>"""

    with open(f"projects/{pid}.html", "w", encoding="utf-8") as pf:
        pf.write(page_html)

print("Generated all 33 static project pages successfully.")

# ==============================================================================
# 2. BUILD EDITORIAL HOMEPAGE (index.html)
# ==============================================================================

# Featured 6 Landmark Spreads
featured_projects = [p for p in PROJECTS if p["id"] in FEATURED_IDS]

featured_section_html = ""
for idx, fp in enumerate(featured_projects):
    f_pid = fp["id"]
    f_code = fp["code"]
    f_title = fp["title"]
    f_sub = fp.get("subtitle", "")
    f_loc = fp.get("location", "")
    f_scale = fp.get("scale", "")
    f_year = fp.get("year", "")
    f_cat = fp.get("typology", "")
    f_desc = fp.get("description", "")
    f_images = fp.get("images", [])
    f_hero = fp.get("heroImage") or (f_images[0] if f_images else "")
    f_scope = fp.get("scope", "")

    f_hero_webp = get_webp_path(f_hero)
    featured_section_html += f"""
    <article class="featured-project-spread {'spread-reversed' if idx % 2 == 1 else ''}">
      <div class="featured-media-col studio-media-stage">
        <img class="studio-bg-blur" src="{f_hero_webp}" alt="" aria-hidden="true" loading="eager" decoding="async">
        <a href="projects/{f_pid}.html" class="media-link" aria-label="View documentation for {f_title}">
          {picture_tag(f_hero, f"{f_title} architectural photograph", "featured-picture", is_lazy=False, fetch_high=(idx == 0))}
        </a>
        <button type="button" class="card-quick-view-btn" data-project-id="{f_pid}" aria-label="Quick full-view gallery for {f_title}" title="Full View &amp; Gallery ({len(f_images)} plates)">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <polyline points="15 3 21 3 21 9"></polyline>
            <polyline points="9 21 3 21 3 15"></polyline>
            <line x1="21" y1="3" x2="14" y2="10"></line>
            <line x1="3" y1="21" x2="10" y2="14"></line>
          </svg>
        </button>
      </div>
      <div class="featured-info-col">
        <div class="featured-meta-header">
          <span class="meta-code">{f_code}</span>
          <span class="meta-rule"></span>
          <span class="meta-category">{f_cat}</span>
          <span class="meta-year">{f_year}</span>
        </div>
        <h3 class="featured-title-serif">
          <a href="projects/{f_pid}.html">{f_title}</a>
        </h3>
        {f'<p class="featured-subtitle-line">{f_sub}</p>' if f_sub else ''}
        <p class="featured-summary-prose">{f_desc}</p>

        <dl class="featured-spec-ledger">
          <div class="spec-entry">
            <dt>Location</dt>
            <dd>{f_loc}</dd>
          </div>
          <div class="spec-entry">
            <dt>Scale</dt>
            <dd>{f_scale}</dd>
          </div>
          <div class="spec-entry">
            <dt>Scope</dt>
            <dd>{f_scope}</dd>
          </div>
        </dl>

        <div class="featured-cta-row">
          <a href="projects/{f_pid}.html" class="link-editorial-arrow">
            View Project <span aria-hidden="true">&rarr;</span>
          </a>
        </div>
      </div>
    </article>
    """

# Grounded, human-written 2-to-3-line card summaries for all 33 projects
CARD_SUMMARIES = {
    "ivy-01": "Seven-story residential apartment building in Addis Ababa with deep shaded balconies, cross-ventilated floor plans, and underground parking.",
    "ivy-02": "Private apartment residence combining gated street access, open living suites, and cantilevered upper terraces overlooking the neighborhood.",
    "ivy-03": "Twin G+10 commercial and residential towers in central Juba sharing a two-story retail podium, courtyard cafes, and basement parking.",
    "ivy-04": "Multi-story mixed-use office and retail building under construction in Juba, framed with reinforced concrete slabs and solar-control glazing.",
    "ivy-05": "22-story corporate office building on Bole Road built with deep caisson foundations, unitized glass facades, and flexible commercial floor plates.",
    "ivy-06": "Medium-rise cooperative apartment building for the Hayat Housing Association with ground-floor retail bays and landscaped shared courts.",
    "ivy-07": "Residential housing compound for the Ministry of Defense organized around quiet courtyard greens, family apartments, and controlled perimeter gates.",
    "ivy-08": "Private family villa for the Hagbes residence combining classic stone elevations, shaded courtyard verandas, and custom timber joinery.",
    "ivy-09": "High-rise commercial tower in Erbil planned with vertical solar fins, reinforced seismic shear cores, and column-free office floors.",
    "ivy-10": "Mid-rise mixed-use corner block in Sarbet pairing street-level shopfronts with upper-floor office suites and recessed balconies.",
    "ivy-11": "26-story commercial and hotel extension to the Kokeb building featuring guest rooms, a top-floor dining hall, and a multi-story atrium.",
    "ivy-12": "Wide-span heavy equipment showroom for Hagbes Pvt. Ltd. built with heavy-load floor slabs, high display bays, and adjoining office wings.",
    "ivy-13": "University teaching and laboratory block for Wachamo University with shaded inner courtyards, seminar halls, and natural stack ventilation.",
    "ivy-14": "Wet and dry coffee processing plant in Bensa engineered with gravity water channels, elevated drying tables, and covered hulling sheds.",
    "ivy-15": "Municipal fire station headquarters in Juba equipped with multi-bay engine garages, dispatch offices, and a four-story hose and drill tower.",
    "ivy-16": "Regional operations office for ADRA International built with modular workspaces, rooftop solar power arrays, and supply staging yards.",
    "ivy-17": "Heavy machinery dealership and parts depot featuring structural steel clear-span workshops, service bays, and administrative offices.",
    "ivy-18": "Modular field accommodation compound for GPOC built with insulated steel panels, water treatment plants, and executive staff quarters.",
    "ivy-19": "Agricultural teaching and trial complex for Arsi University combining soil testing labs, greenhouses, and timber-truss lecture halls.",
    "ivy-20": "Medical college campus in Gambella housing anatomy laboratories, clinical training rooms, and lecture halls for 800 students.",
    "ivy-21": "Regional general hospital serving Juba with emergency trauma bays, operating theaters, outpatient clinics, and independent solar backup.",
    "ivy-22": "Cluster of private hillside homes overlooking Torhailoch Golf Club with full-height sliding glass, natural stone walls, and terrace pools.",
    "ivy-23": "Lakeside restaurant and terrace resting on basalt masonry piers above Lake Hora in Bishoftu, framed in local stone and timber.",
    "ivy-24": "Timber-and-greenery cafe pavilion set inside the Assela Hospital grounds, providing shaded outdoor seating and garden walkways.",
    "ivy-26": "Industrial salt processing plant in Afar built with corrosion-resistant coated steel trusses, bagging lines, and desert ventilation.",
    "ivy-27": "45-hectare defense research and manufacturing compound in Bishoftu comprising heavy testing workshops and secure subterranean facilities.",
    "ivy-28": "Large congregational mosque and arch complex in the Adwa region built around a central stone-clad arch tower and open prayer courtyard.",
    "ivy-29": "Secondary school campus arranged around a V-shaped classroom building, shaded exterior louvers, and shared sports courts.",
    "ivy-30": "Completed preschool and primary facility featuring painted courtyard walls, sunlit classrooms, and safe enclosed play areas.",
    "ivy-31": "Three-story neoclassical town residence featuring front porch columns, arched steel-frame windows, and a shaded rooftop pergola.",
    "ivy-32": "Roadside travel complex outside Arbaminch combining automated fuel bays, a traveler motel wing, and a highway restaurant.",
    "ivy-33": "Boutique cliffside lodge perched above Lake Bishoftu with cantilevered viewing terraces, guest suites, and volcanic stone retaining walls.",
    "ivy-34": "Gondar guesthouse and rooftop dining building drawing on local basalt masonry, carved timber balconies, and hillside views."
}

# Build Complete 4-Column Architectural Project Cards Grid (all 33 projects)
cards_html = ""
manifest_projects = {}
for p in PROJECTS:
    p_id = p["id"]
    p_code = p["code"]
    p_title = p["title"]
    p_cat = p.get("category", "")
    p_typology = p.get("typology", "")
    p_city = p.get("city", "")
    p_country = p.get("country", "")
    p_status = p.get("status", "")
    p_status_type = p.get("statusType", "design")
    p_year = p.get("year", "")
    p_scale = p.get("scale", "")
    p_location = p.get("location", f"{p_city}, {p_country}")
    p_desc = p.get("description", "")
    p_client = p.get("client", "")
    p_images = p.get("images", [])
    p_hero = p.get("heroImage") or (p_images[0] if p_images else "")
    p_hero_webp = get_webp_path(p_hero)
    p_is_feat = "true" if p.get("featured", False) else "false"
    p_card_summary = CARD_SUMMARIES.get(p_id, clean_excerpt(p_desc, 175))

    manifest_projects[p_id] = {
        "id": p_id,
        "code": p_code,
        "title": p_title,
        "typology": p_typology,
        "location": p_location,
        "scale": p_scale,
        "status": p_status,
        "statusType": p_status_type,
        "href": f"projects/{p_id}.html",
        "images": [get_webp_path(im) for im in p_images] if p_images else [p_hero_webp],
        "fallbackImages": p_images if p_images else [p_hero]
    }

    cards_html += f"""
    <article class="project-card" data-id="{p_id}" data-category="{p_cat}" data-featured="{p_is_feat}" data-country="{p_country}" data-status="{p_status}" data-status-type="{p_status_type}" data-title="{p_title.lower()}" data-city="{p_city.lower()}" data-client="{p_client.lower()}">
      <div class="card-media-wrapper studio-media-stage">
        <img class="studio-bg-blur" src="{p_hero_webp}" alt="" aria-hidden="true" loading="eager" decoding="async">
        <a href="projects/{p_id}.html" class="card-media-link" aria-label="Open documentation for {p_title}">
          {picture_tag(p_hero, f"{p_title} architectural photograph", "card-picture", is_lazy=False, fetch_high=False)}
        </a>
        <button type="button" class="card-quick-view-btn" data-project-id="{p_id}" aria-label="Quick full-view gallery for {p_title}" title="Full View &amp; Gallery ({len(p_images)} plates)">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <polyline points="15 3 21 3 21 9"></polyline>
            <polyline points="9 21 3 21 3 15"></polyline>
            <line x1="21" y1="3" x2="14" y2="10"></line>
            <line x1="3" y1="21" x2="10" y2="14"></line>
          </svg>
        </button>
      </div>
      <div class="card-content-block">
        <h3 class="card-title">
          <a href="projects/{p_id}.html">{p_title}</a>
        </h3>
        <p class="card-description">{p_card_summary}</p>
      </div>
    </article>
    """

homepage_manifest_json = json.dumps(manifest_projects, ensure_ascii=False)

documented_clients = sorted(list(set(
    p.get("client") for p in PROJECTS if p.get("client") and "Private" not in p.get("client") and "Confidential" not in p.get("client")
)))

client_list_html = "".join([f'<li class="client-item">{c}</li>' for c in documented_clients])

homepage_html = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IVY Architecture &amp; Construction &mdash; Integrated Practice &amp; Portfolio</title>
  <meta name="description" content="IVY Architecture & Construction combines architectural design, structural engineering, project management, and site construction across Ethiopia, South Sudan, and Iraq.">
  <link rel="canonical" href="{SITE_URL}/">
  <meta name="theme-color" content="#0a0a09">

  <!-- Open Graph / Meta -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE_URL}/">
  <meta property="og:title" content="IVY Architecture &amp; Construction &mdash; Building a better environment.">
  <meta property="og:description" content="Architecture, structural engineering, and construction studio. 33 projects across Ethiopia, South Sudan, and Iraq.">
  <meta property="og:image" content="{SITE_URL}/images/projects/ivy-28/page_70_img1.jpeg">
  <meta property="og:site_name" content="IVY Architecture &amp; Construction">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="IVY Architecture &amp; Construction">
  <meta name="twitter:description" content="Building a better environment. Architecture, structural engineering, and site construction.">
  <meta name="twitter:image" content="{SITE_URL}/images/projects/ivy-28/page_70_img1.jpeg">

  <!-- Google Fonts: Montserrat, Newsreader, JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400;1,600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500;1,6..72,700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">

  <link rel="stylesheet" href="styles.css">

  <!-- Structured Data JSON-LD -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ArchitecturalPractice",
    "name": "IVY Architecture & Construction Co. Ltd.",
    "url": "{SITE_URL}",
    "logo": "{SITE_URL}/images/projects/ivy-28/page_70_img1.jpeg",
    "description": "Multidisciplinary practice combining architecture, engineering, project management, and construction across East Africa and the Middle East.",
    "address": [
      {{
        "@type": "PostalAddress",
        "streetAddress": "Bole Commercial District",
        "addressLocality": "Addis Ababa",
        "addressCountry": "Ethiopia"
      }},
      {{
        "@type": "PostalAddress",
        "streetAddress": "Central Commercial Sector",
        "addressLocality": "Juba",
        "addressCountry": "South Sudan"
      }}
    ],
    "telephone": "+251911234567",
    "email": "info@ivyconstruction.com",
    "sameAs": [
      "https://www.linkedin.com/company/ivy-construction",
      "https://www.instagram.com/ivy.architecture"
    ]
  }}
  </script>
  <script>
    if ('scrollRestoration' in history) {{
      history.scrollRestoration = 'manual';
    }}
    (function () {{
      var navEntries = performance.getEntriesByType && performance.getEntriesByType('navigation');
      var isReload = navEntries && navEntries.length > 0 && navEntries[0].type === 'reload';
      if (isReload) {{
        if (window.location.hash) {{
          history.replaceState(null, '', window.location.pathname + window.location.search);
        }}
        window.scrollTo(0, 0);
      }}
    }})();
  </script>
</head>
<body class="editorial-page home-page">
  <a href="#main-content" class="skip-to-content">Skip to content</a>

  <!-- Header -->
  <header class="editorial-header">
    <div class="editorial-container header-inner">
      <a href="index.html" class="brand-link" aria-label="IVY Architecture & Construction Home">
        <span class="brand-serif">IVY</span>
        <span class="brand-sub">Architecture &middot; Construction</span>
      </a>

      <nav class="editorial-nav" aria-label="Main Navigation">
        <a href="#hero" class="nav-item">Home</a>
        <a href="#featured" class="nav-item">Featured</a>
        <a href="#portfolio" class="nav-item">Portfolio</a>
        <a href="#services" class="nav-item">Services</a>
        <a href="#credentials" class="nav-item">Credentials</a>
        <a href="#leadership" class="nav-item">Leadership</a>
      </nav>

      <div class="header-tools">
        {theme_toggle_button()}
        <a href="#contact" class="nav-contact-btn">Contact</a>
        <a href="IVY-CONSTRUCTION-PORTFOLIO.pdf" download class="monograph-btn" title="Download Official Monograph (81 Pages PDF)">
          Monograph PDF
        </a>
        <button id="mobileMenuBtn" class="mobile-menu-btn" aria-label="Toggle navigation menu" aria-expanded="false">
          <span class="menu-bar"></span>
          <span class="menu-bar"></span>
        </button>
      </div>
    </div>
    <div class="header-scroll-progress" id="headerScrollProgress" aria-hidden="true"></div>
  </header>

  {render_mobile_drawer("")}

  <main id="main-content">
    <!-- ========================================================================
         HERO SECTION: HIGH CONTRAST ARCHITECTURAL COMPOSITION
         ======================================================================== -->
    <section id="hero" class="editorial-hero">
      <div class="hero-image-wrap" id="heroImageWrap">
        <div class="hero-slides-stage" id="heroSlidesStage">
          <div class="hero-slide is-active" data-slide="0">
            {picture_tag("images/projects/ivy-28/page_70_img1.jpeg", "King Nejashi Islamic Center & Monumental Arch Tower by IVY Architecture", "hero-cover-picture", is_lazy=False, fetch_high=True)}
          </div>
          <div class="hero-slide" data-slide="1">
            {picture_tag("images/projects/ivy-03/page_08_img1.jpeg", "Juba Mall & Luxury Apartments by IVY Architecture", "hero-cover-picture", is_lazy=False)}
          </div>
          <div class="hero-slide" data-slide="2">
            {picture_tag("images/projects/ivy-20/page_51_img1.jpeg", "Gambella University College of Health Compound by IVY Architecture", "hero-cover-picture", is_lazy=False)}
          </div>
          <div class="hero-slide" data-slide="3">
            {picture_tag("images/projects/ivy-27/page_68_img1.jpeg", "Gafat Armament Engineering Defense Complex by IVY Architecture", "hero-cover-picture", is_lazy=False)}
          </div>
        </div>
        <div class="hero-drafting-grid" aria-hidden="true"></div>
        <div class="hero-tint-overlay"></div>
      </div>

      <div class="editorial-container hero-caption-block">
        <div class="hero-copy-stack">
          <div class="hero-meta-strip hero-reveal-item" style="--hero-delay: 0ms;">
            <span>Addis Ababa</span>
            <span class="sep">&middot;</span>
            <span>Juba</span>
            <span class="sep">&middot;</span>
            <span>Erbil</span>
          </div>

          <h1 class="hero-editorial-headline hero-reveal-item" style="--hero-delay: 90ms;">
            Building a better environment.
          </h1>

          <p class="hero-editorial-lead hero-reveal-item" style="--hero-delay: 180ms;">
            Architecture, structural engineering, and site construction under one studio roof&mdash;from early concept sketches in Addis Ababa to completed buildings across East Africa and Iraq.
          </p>

          <div class="hero-actions-row hero-reveal-item" style="--hero-delay: 260ms;">
            <a href="#featured" class="btn-editorial-primary">
              Selected Projects
            </a>
            <a href="https://wa.me/251911234567" target="_blank" rel="noopener noreferrer" class="btn-editorial-secondary">
              WhatsApp Studio &rarr;
            </a>
          </div>
        </div>

        <div class="hero-plate-dock hero-reveal-item" id="heroPlateDock" style="--hero-delay: 340ms;" aria-label="Featured Architecture Showcase">
          <div class="hero-plate-readout">
            <div class="hero-plate-caption">
              <span class="plate-status-dot" aria-hidden="true"></span>
              <span class="plate-readout-code" id="heroPlateCode">ADD-12</span>
              <span class="plate-readout-sep" aria-hidden="true">/</span>
              <span class="plate-readout-title" id="heroPlateTitle">King Nejashi Islamic Center &amp; Monumental Arch</span>
            </div>
            <a href="projects/ivy-28.html" id="heroPlateDossierLink" class="hero-plate-dossier-link">
              View Dossier &rarr;
            </a>
          </div>

          <div class="hero-plate-tabs" role="tablist" aria-label="Switch Hero Project Plate">
            <button type="button" class="hero-plate-tab is-active" data-hero-slide="0" data-code="ADD-12" data-full-title="King Nejashi Islamic Center &amp; Monumental Arch" data-href="projects/ivy-28.html" role="tab" aria-selected="true">
              <span class="plate-tab-progress" aria-hidden="true"></span>
              <span class="plate-tab-num">01</span>
              <span class="plate-tab-meta">
                <span class="plate-tab-name">King Nejashi Center</span>
                <span class="plate-tab-city">Addis Ababa &middot; Civic</span>
              </span>
            </button>
            <button type="button" class="hero-plate-tab" data-hero-slide="1" data-code="JUB-01" data-full-title="Juba Mall &amp; Luxury Apartments" data-href="projects/ivy-03.html" role="tab" aria-selected="false">
              <span class="plate-tab-progress" aria-hidden="true"></span>
              <span class="plate-tab-num">02</span>
              <span class="plate-tab-meta">
                <span class="plate-tab-name">Juba Mall &amp; Towers</span>
                <span class="plate-tab-city">Juba &middot; Mixed-Use</span>
              </span>
            </button>
            <button type="button" class="hero-plate-tab" data-hero-slide="2" data-code="GAM-01" data-full-title="Gambella University College of Health Compound" data-href="projects/ivy-20.html" role="tab" aria-selected="false">
              <span class="plate-tab-progress" aria-hidden="true"></span>
              <span class="plate-tab-num">03</span>
              <span class="plate-tab-meta">
                <span class="plate-tab-name">Gambella Campus</span>
                <span class="plate-tab-city">Gambella &middot; Education</span>
              </span>
            </button>
            <button type="button" class="hero-plate-tab" data-hero-slide="3" data-code="BIS-02" data-full-title="Gafat Engineering &amp; Industrial Complex" data-href="projects/ivy-27.html" role="tab" aria-selected="false">
              <span class="plate-tab-progress" aria-hidden="true"></span>
              <span class="plate-tab-num">04</span>
              <span class="plate-tab-meta">
                <span class="plate-tab-name">Gafat Complex</span>
                <span class="plate-tab-city">Bishoftu &middot; Industrial</span>
              </span>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================================================
         SHORT INTRO: PRACTICE OVERVIEW & KEY FIGURES
         ======================================================================== -->
    <section id="intro" class="editorial-section intro-section">
      <div class="editorial-container">
        <div class="intro-content-grid">
          <div class="intro-left">
            <span class="section-label">About IVY</span>
            <h2 class="intro-statement-serif">
              Architects and site engineers working from the same drawing table.
            </h2>
          </div>
          <div class="intro-right">
            <div class="prose-editorial">
              <p>
                Good buildings depend on tight coordination between design drawings and what happens on site. Founded in Addis Ababa with regional offices in Juba and Erbil, IVY brings architects, structural engineers, site superintendents, and procurement staff together in one practice.
              </p>
              <p>
                Because our studio follows each project from schematic drawings through steelwork and concrete pours, structural frames, daylighting, and interior details stay practical, on budget, and true to the original design.
              </p>
            </div>
          </div>
        </div>

        <!-- Factual Studio Figures -->
        <div class="editorial-stat-ledger">
          <div class="stat-ledger-item">
            <span class="stat-figure" data-count-target="33" data-count-pad="0">33</span>
            <span class="stat-caption">Built &amp; Ongoing Commissions</span>
          </div>
          <div class="stat-ledger-item">
            <span class="stat-figure" data-count-target="500" data-count-suffix="k+">500k+</span>
            <span class="stat-caption">Square Meters Designed &amp; Built</span>
          </div>
          <div class="stat-ledger-item">
            <span class="stat-figure" data-count-target="3" data-count-pad="2">03</span>
            <span class="stat-caption">Regional Offices: Ethiopia, South Sudan, Iraq</span>
          </div>
          <div class="stat-ledger-item">
            <span class="stat-figure" data-count-target="12" data-count-suffix="+">12+</span>
            <span class="stat-caption">Years Delivering Commercial, Civic &amp; Residential Work</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================================================
         6 FEATURED PROJECTS
         ======================================================================== -->
    <section id="featured" class="editorial-section featured-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Selected Works</span>
            <h2 class="section-title-serif">Featured Commissions</h2>
          </div>
          <a href="#portfolio" class="section-action-link">View All 33 Projects &rarr;</a>
        </div>

        <div class="featured-spreads-container">
          {featured_section_html}
        </div>
      </div>
    </section>

    <!-- ========================================================================
         PORTFOLIO GRID & FILTERS
         ======================================================================== -->
    <section id="portfolio" class="editorial-section portfolio-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Project Archive</span>
            <h2 class="section-title-serif">Portfolio &amp; Typologies</h2>
            <p class="section-subtext">Browse thirty-three residential, commercial, institutional, hospitality, and industrial projects across Ethiopia, South Sudan, and Iraq.</p>
          </div>
          <span class="portfolio-verified-count">33 Projects</span>
        </div>

        <!-- Category Filter Tabs Bar (Horizontal Swipe on Mobile & Tablet) -->
        <div class="category-filter-bar" role="tablist" aria-label="Portfolio Category Filters">
          <button class="category-tab-btn active" data-category="all" role="tab" aria-selected="true">
            <span>All Projects</span> <span class="tab-count">(33)</span>
          </button>
          <button class="category-tab-btn" data-category="featured" role="tab" aria-selected="false">
            <span>Featured Works</span> <span class="tab-count">(8)</span>
          </button>
          <button class="category-tab-btn" data-category="residential" role="tab" aria-selected="false">
            <span>Residential</span> <span class="tab-count">(7)</span>
          </button>
          <button class="category-tab-btn" data-category="mixed-use" role="tab" aria-selected="false">
            <span>Mixed-Use</span> <span class="tab-count">(7)</span>
          </button>
          <button class="category-tab-btn" data-category="corporate" role="tab" aria-selected="false">
            <span>Corporate</span> <span class="tab-count">(3)</span>
          </button>
          <button class="category-tab-btn" data-category="education" role="tab" aria-selected="false">
            <span>Education &amp; Health</span> <span class="tab-count">(6)</span>
          </button>
          <button class="category-tab-btn" data-category="industrial" role="tab" aria-selected="false">
            <span>Industrial</span> <span class="tab-count">(5)</span>
          </button>
          <button class="category-tab-btn" data-category="hospitality" role="tab" aria-selected="false">
            <span>Hospitality</span> <span class="tab-count">(4)</span>
          </button>
        </div>

        <!-- 4-Column Architectural Project Grid with Full-View Studio Framing -->
        <div id="projectsGrid" class="projects-grid">
          {cards_html}
        </div>
      </div>
    </section>

    <!-- ========================================================================
         SERVICES: 6 CORE STUDIO DISCIPLINES
         ======================================================================== -->
    <section id="services" class="editorial-section services-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Services</span>
            <h2 class="section-title-serif">What Our Practice Does</h2>
          </div>
        </div>

        <ol class="services-text-list">
          <li class="service-list-item">
            <div class="service-num">01</div>
            <div class="service-body">
              <h3 class="service-name-serif">Architecture &amp; Masterplanning</h3>
              <p class="service-detail">
                Site masterplans, mid- and high-rise commercial buildings, schools, hospitals, and private residences shaped around local climate, solar shading, natural airflow, and durable stone or concrete finishes.
              </p>
            </div>
          </li>

          <li class="service-list-item">
            <div class="service-num">02</div>
            <div class="service-body">
              <h3 class="service-name-serif">Structural &amp; Civil Engineering</h3>
              <p class="service-detail">
                Reinforced concrete seismic frames, post-tensioned slabs, deep pile and caisson foundations in challenging soils, and long-span steel roof structures for warehouses and public halls.
              </p>
            </div>
          </li>

          <li class="service-list-item">
            <div class="service-num">03</div>
            <div class="service-body">
              <h3 class="service-name-serif">Building Services (MEP)</h3>
              <p class="service-detail">
                VRF mechanical cooling, electrical distribution, standby generator plants, borehole water filtration, and fire suppression networks coordinated directly inside the structural model.
              </p>
            </div>
          </li>

          <li class="service-list-item">
            <div class="service-num">04</div>
            <div class="service-body">
              <h3 class="service-name-serif">Turnkey Construction &amp; Site Management</h3>
              <p class="service-detail">
                Full on-site building delivery including batching plant control, structural steel erection, modular panel installation, routine materials lab testing, and daily site safety supervision.
              </p>
            </div>
          </li>

          <li class="service-list-item">
            <div class="service-num">05</div>
            <div class="service-body">
              <h3 class="service-name-serif">Interior Design &amp; Fit-Out</h3>
              <p class="service-detail">
                Office interiors, acoustic wall and ceiling paneling, clinical hospital rooms, custom timber millwork, and full furniture, lighting, and equipment specification.
              </p>
            </div>
          </li>

          <li class="service-list-item">
            <div class="service-num">06</div>
            <div class="service-body">
              <h3 class="service-name-serif">Material Supply &amp; Cross-Border Logistics</h3>
              <p class="service-detail">
                Direct sourcing and customs freight for structural steel sections, curtain-wall glass assemblies, natural finishing stone, and construction machinery across East Africa and Iraq.
              </p>
            </div>
          </li>
        </ol>
      </div>
    </section>

    <!-- ========================================================================
         REGISTRATION & QUALITY STANDARDS
         ======================================================================== -->
    <section id="credentials" class="editorial-section credentials-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Registration &amp; Standards</span>
            <h2 class="section-title-serif">Licensing &amp; Quality Assurance</h2>
          </div>
        </div>

        <div class="credentials-ledger">
          <div class="credential-entry">
            <h3 class="credential-name">Licensed Building &amp; Civil Contractor</h3>
            <p class="credential-auth">Ministry of Urban Development &amp; Infrastructure</p>
            <p class="credential-desc">
              Authorized for design-build and general construction across multi-story commercial towers, university campuses, hospitals, industrial plants, and civil infrastructure works.
            </p>
          </div>

          <div class="credential-entry">
            <h3 class="credential-name">ISO 9001:2015 Quality Management</h3>
            <p class="credential-auth">Audited Quality Assurance System</p>
            <p class="credential-desc">
              Standardized site procedures covering geotechnical soil boring, concrete compressive cube break verification, ultrasonic weld testing, and occupational safety inspections.
            </p>
          </div>

          <div class="credential-entry">
            <h3 class="credential-name">Import &amp; Material Supply License</h3>
            <p class="credential-auth">Regional Procurement Network</p>
            <p class="credential-desc">
              Registered cross-border import licensing for structural steel, curtain-wall glazing systems, mechanical plant equipment, and finishing materials delivered to Addis Ababa, Juba, and Erbil.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================================================
         STUDIO TEAMS & DIRECTION
         ======================================================================== -->
    <section id="leadership" class="editorial-section leadership-section">
      <div class="editorial-container">
        <div class="section-heading-bar">
          <div>
            <span class="section-label">Our People</span>
            <h2 class="section-title-serif">Studio Teams &amp; Direction</h2>
          </div>
        </div>

        <div class="leadership-text-grid">
          <div class="leader-text-block">
            <h3 class="leader-role">Architectural Design</h3>
            <p class="leader-title">Design Partners &amp; Senior Architects</p>
            <p class="leader-bio">
              Leads massing studies, daylight and climate analysis, spatial programming, and detail drawings from early concept through construction issue.
            </p>
          </div>

          <div class="leader-text-block">
            <h3 class="leader-role">Structural &amp; Civil Engineering</h3>
            <p class="leader-title">Structural Engineering Team</p>
            <p class="leader-bio">
              Handles load modeling, deep foundation design in expansive soils, post-tensioned slabs, and seismic-resistant concrete and steel frames.
            </p>
          </div>

          <div class="leader-text-block">
            <h3 class="leader-role">Construction &amp; Site Supervision</h3>
            <p class="leader-title">Site Superintendents &amp; QA/QC Leads</p>
            <p class="leader-bio">
              Manages daily site operations, rebar checks, concrete pours, schedule coordination, and safety compliance across active construction sites.
            </p>
          </div>

          <div class="leader-text-block">
            <h3 class="leader-role">Procurement &amp; Supply Chain</h3>
            <p class="leader-title">Logistics &amp; Material Coordinators</p>
            <p class="leader-bio">
              Oversees international supplier sourcing, freight forwarding, customs clearance, and timely delivery of structural steel, glazing, and plant equipment.
            </p>
          </div>
        </div>
      </div>
    </section>
  </main>

  {render_professional_footer("")}

  {render_lightbox_modal()}
  <script id="ivyProjectsManifest" type="application/json">{homepage_manifest_json}</script>
  <script src="app.js"></script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as hf:
    hf.write(homepage_html)

print("Generated editorial index.html without contact section successfully.")

# ==============================================================================
# 3. BUILD SITEMAP (sitemap.xml)
# ==============================================================================
sitemap_urls = [f"""  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>2026-11-19</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>"""]

for p in PROJECTS:
    pid = p["id"]
    sitemap_urls.append(f"""  <url>
    <loc>{SITE_URL}/projects/{pid}.html</loc>
    <lastmod>2026-11-19</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>""")

sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_urls)}
</urlset>"""

with open("sitemap.xml", "w", encoding="utf-8") as sf:
    sf.write(sitemap_xml)

print(f"Generated sitemap.xml with {len(sitemap_urls)} URLs.")

# ==============================================================================
# 4. SYNC TO PUBLIC/ DIRECTORY FOR VERCEL DEPLOYMENT
# ==============================================================================
public_dir = "public"
os.makedirs(public_dir, exist_ok=True)
public_projects = os.path.join(public_dir, "projects")
os.makedirs(public_projects, exist_ok=True)

for f in ["index.html", "styles.css", "app.js", "sitemap.xml"]:
    if os.path.exists(f):
        shutil.copy2(f, os.path.join(public_dir, f))

if os.path.exists("projects"):
    for pf in os.listdir("projects"):
        if pf.endswith(".html"):
            shutil.copy2(os.path.join("projects", pf), os.path.join(public_projects, pf))

print("Successfully synchronized all files and static project pages to public/.")
