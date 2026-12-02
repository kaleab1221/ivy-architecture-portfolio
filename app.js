/**
 * IVY ARCHITECTURE & CONSTRUCTION — INTERACTIVE CONTROLLER
 * Handles:
 * 1. Theme Toggle (Dark / Light with LocalStorage Persistence)
 * 2. Hybrid Project Card Grid Category Tabs, Live Search, Region & Status Filters
 * 3. Interactive Full-View Architectural Lightbox Modal (Cards, Featured & Detail Plates)
 * 4. Header Scroll Progress Bar, Glassmorphism & Active Section Scroll Spy
 * 5. Animated Practice Ledger Counters & Smooth Scroll Reveals
 * 6. Mobile Navigation Drawer & Smooth Anchor Scrolling
 */

(function () {
  'use strict';

  if ('scrollRestoration' in history) {
    history.scrollRestoration = 'manual';
  }

  function isPageReload() {
    const navEntries = performance.getEntriesByType && performance.getEntriesByType('navigation');
    if (navEntries && navEntries.length > 0) {
      return navEntries[0].type === 'reload';
    }
    return false;
  }

  function enforceTopOnReload() {
    if (isPageReload() || !window.location.hash) {
      if (window.location.hash) {
        history.replaceState(null, '', window.location.pathname + window.location.search);
      }
      window.scrollTo({ top: 0, left: 0, behavior: 'auto' });
    }
  }

  enforceTopOnReload();
  window.addEventListener('pageshow', enforceTopOnReload);
  window.addEventListener('load', () => {
    if (isPageReload() || !window.location.hash) {
      setTimeout(() => window.scrollTo({ top: 0, left: 0, behavior: 'auto' }), 0);
    }
  });

  const prefersReducedMotion = window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // State Management
  const state = {
    theme: localStorage.getItem('ivy-editorial-theme') || 'dark',
    activeCategory: 'all',
    searchQuery: '',
    countryFilter: 'all',
    statusFilter: 'all',
    lightbox: {
      isOpen: false,
      project: null,
      index: 0,
      lastFocused: null
    }
  };

  // DOM References
  const dom = {
    html: document.documentElement,
    header: document.querySelector('.editorial-header'),
    scrollProgress: document.getElementById('headerScrollProgress'),
    themeToggleBtn: document.getElementById('themeToggleBtn'),
    navItems: document.querySelectorAll('.editorial-nav .nav-item'),
    // Hybrid Card Grid & Multi-Filters
    categoryTabs: document.querySelectorAll('.category-tab-btn'),
    projectSearchInput: document.getElementById('projectSearchInput'),
    countrySelect: document.getElementById('portfolioCountryFilter'),
    statusSelect: document.getElementById('portfolioStatusFilter'),
    resetFiltersBtn: document.getElementById('resetPortfolioFilters'),
    emptyResetBtn: document.getElementById('emptyResetBtn'),
    emptyState: document.getElementById('portfolioEmptyState'),
    gridCountIndicator: document.getElementById('gridCountIndicator'),
    projectCards: document.querySelectorAll('.project-card'),
    // Form (if present)
    consultationBriefForm: document.getElementById('consultationBriefForm'),
    formFeedbackBanner: document.getElementById('formFeedbackBanner'),
    // Lightbox
    lightbox: document.getElementById('ivyLightbox'),
    lightboxBackdrop: document.getElementById('lightboxBackdrop'),
    lightboxCloseBtn: document.getElementById('lightboxCloseBtn'),
    lightboxPrevBtn: document.getElementById('lightboxPrevBtn'),
    lightboxNextBtn: document.getElementById('lightboxNextBtn'),
    lightboxImage: document.getElementById('lightboxImage'),
    lightboxBackdropBlur: document.getElementById('lightboxBackdropBlur'),
    lightboxCode: document.getElementById('lightboxCode'),
    lightboxTypology: document.getElementById('lightboxTypology'),
    lightboxStatus: document.getElementById('lightboxStatus'),
    lightboxCounter: document.getElementById('lightboxCounter'),
    lightboxTitle: document.getElementById('lightboxTitle'),
    lightboxLocation: document.getElementById('lightboxLocation'),
    lightboxThumbs: document.getElementById('lightboxThumbs'),
    lightboxDossierLink: document.getElementById('lightboxDossierLink')
  };

  // ============================================================================
  // 1. THEME MANAGEMENT
  // ============================================================================
  function initTheme() {
    dom.html.setAttribute('data-theme', state.theme);
    updateThemeButtonLabel();

    if (dom.themeToggleBtn) {
      dom.themeToggleBtn.addEventListener('click', toggleTheme);
    }
  }

  function toggleTheme() {
    state.theme = state.theme === 'dark' ? 'light' : 'dark';
    dom.html.setAttribute('data-theme', state.theme);
    localStorage.setItem('ivy-editorial-theme', state.theme);
    updateThemeButtonLabel();
  }

  function updateThemeButtonLabel() {
    if (!dom.themeToggleBtn) return;
    const nextTheme = state.theme === 'dark' ? 'light' : 'dark';
    dom.themeToggleBtn.setAttribute('aria-label', `Switch to ${nextTheme} theme`);
    dom.themeToggleBtn.setAttribute('title', `Switch to ${nextTheme} theme`);
  }

  // ============================================================================
  // 2. HYBRID CARD GRID MULTI-FILTERING & LIVE SEARCH
  // ============================================================================
  function initCardGrid() {
    if (!dom.projectCards || dom.projectCards.length === 0) return;

    if (dom.categoryTabs) {
      dom.categoryTabs.forEach((btn) => {
        btn.addEventListener('click', () => {
          dom.categoryTabs.forEach((b) => {
            b.classList.remove('active');
            b.setAttribute('aria-selected', 'false');
          });
          btn.classList.add('active');
          btn.setAttribute('aria-selected', 'true');

          state.activeCategory = btn.getAttribute('data-category') || 'all';
          applyGridFilter();
        });
      });
    }

    if (dom.projectSearchInput) {
      dom.projectSearchInput.addEventListener('input', (e) => {
        state.searchQuery = e.target.value.trim().toLowerCase();
        applyGridFilter();
      });
    }

    if (dom.countrySelect) {
      dom.countrySelect.addEventListener('change', (e) => {
        state.countryFilter = e.target.value || 'all';
        applyGridFilter();
      });
    }

    if (dom.statusSelect) {
      dom.statusSelect.addEventListener('change', (e) => {
        state.statusFilter = e.target.value || 'all';
        applyGridFilter();
      });
    }

    if (dom.resetFiltersBtn) {
      dom.resetFiltersBtn.addEventListener('click', resetAllPortfolioFilters);
    }
    if (dom.emptyResetBtn) {
      dom.emptyResetBtn.addEventListener('click', resetAllPortfolioFilters);
    }

    applyGridFilter();
  }

  function resetAllPortfolioFilters() {
    state.activeCategory = 'all';
    state.searchQuery = '';
    state.countryFilter = 'all';
    state.statusFilter = 'all';

    if (dom.categoryTabs) {
      dom.categoryTabs.forEach((b) => {
        const isAll = b.getAttribute('data-category') === 'all';
        b.classList.toggle('active', isAll);
        b.setAttribute('aria-selected', isAll ? 'true' : 'false');
      });
    }
    if (dom.projectSearchInput) dom.projectSearchInput.value = '';
    if (dom.countrySelect) dom.countrySelect.value = 'all';
    if (dom.statusSelect) dom.statusSelect.value = 'all';

    applyGridFilter();
  }

  function applyGridFilter() {
    let visibleCount = 0;
    const totalCount = dom.projectCards.length;

    dom.projectCards.forEach((card) => {
      const cat = card.getAttribute('data-category') || '';
      const isFeatured = card.getAttribute('data-featured') === 'true';
      const title = card.getAttribute('data-title') || '';
      const city = card.getAttribute('data-city') || '';
      const country = card.getAttribute('data-country') || '';
      const statusType = card.getAttribute('data-status-type') || '';
      const client = card.getAttribute('data-client') || '';

      let matchCategory = false;
      if (state.activeCategory === 'all') {
        matchCategory = true;
      } else if (state.activeCategory === 'featured') {
        matchCategory = isFeatured;
      } else if (state.activeCategory === 'education') {
        matchCategory = cat === 'education' || cat === 'healthcare';
      } else {
        matchCategory = cat === state.activeCategory;
      }

      const matchCountry = state.countryFilter === 'all' || country === state.countryFilter;
      const matchStatus = state.statusFilter === 'all' || statusType === state.statusFilter;

      let matchSearch = true;
      if (state.searchQuery) {
        const haystack = `${title} ${city} ${country} ${client} ${cat}`.toLowerCase();
        matchSearch = haystack.includes(state.searchQuery);
      }

      if (matchCategory && matchCountry && matchStatus && matchSearch) {
        card.style.display = '';
        visibleCount++;
      } else {
        card.style.display = 'none';
      }
    });

    if (dom.gridCountIndicator) {
      dom.gridCountIndicator.textContent = `Showing ${visibleCount} of ${totalCount} projects`;
    }

    const hasActiveFilter =
      state.activeCategory !== 'all' ||
      state.searchQuery !== '' ||
      state.countryFilter !== 'all' ||
      state.statusFilter !== 'all';

    if (dom.resetFiltersBtn) {
      dom.resetFiltersBtn.hidden = !hasActiveFilter;
    }
    if (dom.emptyState) {
      dom.emptyState.hidden = visibleCount > 0;
    }
  }

  // ============================================================================
  // 3. INTERACTIVE FULL-VIEW ARCHITECTURAL LIGHTBOX
  // ============================================================================
  function initLightbox() {
    if (!dom.lightbox) return;

    // Load manifest (homepage) or single-project gallery data (detail page)
    let projectsMap = null;
    const manifestEl = document.getElementById('ivyProjectsManifest');
    if (manifestEl) {
      try {
        projectsMap = JSON.parse(manifestEl.textContent || '{}');
      } catch (e) {
        projectsMap = null;
      }
    }

    let detailProject = null;
    const detailEl = document.getElementById('ivyProjectGalleryData');
    if (detailEl) {
      try {
        detailProject = JSON.parse(detailEl.textContent || 'null');
      } catch (e) {
        detailProject = null;
      }
    }

    // Homepage quick-view buttons (cards & featured spreads)
    if (projectsMap) {
      document.querySelectorAll('.card-quick-view-btn[data-project-id]').forEach((btn) => {
        btn.addEventListener('click', (e) => {
          e.preventDefault();
          e.stopPropagation();
          const pid = btn.getAttribute('data-project-id');
          if (pid && projectsMap[pid]) {
            openLightbox(projectsMap[pid], 0, btn);
          }
        });
      });
    }

    // Project detail page plates & hero click-to-zoom
    if (detailProject) {
      document.querySelectorAll('.project-hero-stage, .gallery-media-stage').forEach((stage) => {
        stage.addEventListener('click', (e) => {
          const idx = parseInt(stage.getAttribute('data-gallery-index') || '0', 10) || 0;
          const zoomBtn = e.target.closest('.gallery-zoom-btn');
          openLightbox(detailProject, idx, zoomBtn || stage);
        });
      });
    }

    if (dom.lightboxCloseBtn) {
      dom.lightboxCloseBtn.addEventListener('click', closeLightbox);
    }
    if (dom.lightboxBackdrop) {
      dom.lightboxBackdrop.addEventListener('click', closeLightbox);
    }
    if (dom.lightboxPrevBtn) {
      dom.lightboxPrevBtn.addEventListener('click', () => stepLightbox(-1));
    }
    if (dom.lightboxNextBtn) {
      dom.lightboxNextBtn.addEventListener('click', () => stepLightbox(1));
    }

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
      if (!state.lightbox.isOpen) return;
      if (e.key === 'Escape') {
        closeLightbox();
      } else if (e.key === 'ArrowLeft') {
        stepLightbox(-1);
      } else if (e.key === 'ArrowRight') {
        stepLightbox(1);
      }
    });

    // Touch swipe navigation on mobile & tablet
    let touchStartX = 0;
    const stageEl = dom.lightbox.querySelector('.ivy-lightbox-stage');
    if (stageEl) {
      stageEl.addEventListener('touchstart', (e) => {
        if (e.changedTouches && e.changedTouches[0]) {
          touchStartX = e.changedTouches[0].clientX;
        }
      }, { passive: true });

      stageEl.addEventListener('touchend', (e) => {
        if (!e.changedTouches || !e.changedTouches[0]) return;
        const deltaX = e.changedTouches[0].clientX - touchStartX;
        if (Math.abs(deltaX) > 48) {
          stepLightbox(deltaX > 0 ? -1 : 1);
        }
      }, { passive: true });
    }
  }

  function openLightbox(project, startIndex, triggerEl) {
    if (!dom.lightbox || !project) return;
    state.lightbox.isOpen = true;
    state.lightbox.project = project;
    state.lightbox.index = Math.max(0, Math.min(startIndex || 0, (project.images || []).length - 1));
    state.lightbox.lastFocused = triggerEl || document.activeElement;

    if (dom.lightboxCode) dom.lightboxCode.textContent = project.code || '';
    if (dom.lightboxTypology) dom.lightboxTypology.textContent = project.typology || '';
    if (dom.lightboxStatus) {
      dom.lightboxStatus.textContent = project.status || '';
      dom.lightboxStatus.className = `status-pill status-${project.statusType || 'design'}`;
    }
    if (dom.lightboxTitle) dom.lightboxTitle.textContent = project.title || '';
    if (dom.lightboxLocation) {
      const parts = [project.location, project.scale].filter(Boolean);
      dom.lightboxLocation.textContent = parts.join(' · ');
    }
    if (dom.lightboxDossierLink) {
      if (project.href) {
        dom.lightboxDossierLink.href = project.href;
        dom.lightboxDossierLink.style.display = 'inline-flex';
      } else {
        dom.lightboxDossierLink.style.display = 'none';
      }
    }

    renderLightboxThumbs();
    renderLightboxPlate();

    dom.lightbox.classList.add('is-open');
    dom.lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';

    if (dom.lightboxCloseBtn) {
      dom.lightboxCloseBtn.focus({ preventScroll: true });
    }
  }

  function closeLightbox() {
    if (!dom.lightbox || !state.lightbox.isOpen) return;
    state.lightbox.isOpen = false;
    dom.lightbox.classList.remove('is-open');
    dom.lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';

    if (state.lightbox.lastFocused && typeof state.lightbox.lastFocused.focus === 'function') {
      state.lightbox.lastFocused.focus({ preventScroll: true });
    }
  }

  function stepLightbox(delta) {
    const imgs = (state.lightbox.project && state.lightbox.project.images) || [];
    if (imgs.length <= 1) return;
    state.lightbox.index = (state.lightbox.index + delta + imgs.length) % imgs.length;
    renderLightboxPlate();
  }

  function renderLightboxThumbs() {
    if (!dom.lightboxThumbs || !state.lightbox.project) return;
    const imgs = state.lightbox.project.images || [];
    const fallbacks = state.lightbox.project.fallbackImages || imgs;
    dom.lightboxThumbs.innerHTML = '';

    if (imgs.length <= 1) {
      dom.lightboxThumbs.style.display = 'none';
      return;
    }

    dom.lightboxThumbs.style.display = 'flex';
    imgs.forEach((src, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `lightbox-thumb-btn${idx === state.lightbox.index ? ' is-active' : ''}`;
      btn.setAttribute('aria-label', `View plate ${idx + 1}`);

      const img = document.createElement('img');
      img.src = src;
      img.alt = '';
      img.onerror = () => {
        if (fallbacks[idx] && img.src !== fallbacks[idx]) img.src = fallbacks[idx];
      };

      btn.appendChild(img);
      btn.addEventListener('click', () => {
        state.lightbox.index = idx;
        renderLightboxPlate();
      });
      dom.lightboxThumbs.appendChild(btn);
    });
  }

  function renderLightboxPlate() {
    const project = state.lightbox.project;
    if (!project) return;
    const imgs = project.images || [];
    const fallbacks = project.fallbackImages || imgs;
    const idx = state.lightbox.index;
    const src = imgs[idx] || '';
    const fallback = fallbacks[idx] || src;

    if (dom.lightboxImage) {
      dom.lightboxImage.style.opacity = '0.35';
      dom.lightboxImage.onerror = () => {
        if (fallback && dom.lightboxImage.src !== fallback) {
          dom.lightboxImage.src = fallback;
        }
      };
      dom.lightboxImage.onload = () => {
        dom.lightboxImage.style.opacity = '1';
      };
      dom.lightboxImage.src = src;
      dom.lightboxImage.alt = `${project.title || 'Project'} — Plate ${idx + 1}`;
    }

    if (dom.lightboxBackdropBlur) {
      dom.lightboxBackdropBlur.src = src;
    }

    if (dom.lightboxCounter) {
      const cur = String(idx + 1).padStart(2, '0');
      const total = String(imgs.length || 1).padStart(2, '0');
      dom.lightboxCounter.textContent = `${cur} / ${total}`;
    }

    const disableNav = imgs.length <= 1;
    if (dom.lightboxPrevBtn) dom.lightboxPrevBtn.disabled = disableNav;
    if (dom.lightboxNextBtn) dom.lightboxNextBtn.disabled = disableNav;

    if (dom.lightboxThumbs) {
      dom.lightboxThumbs.querySelectorAll('.lightbox-thumb-btn').forEach((btn, bIdx) => {
        btn.classList.toggle('is-active', bIdx === idx);
      });
    }
  }

  // ============================================================================
  // 4. HEADER SCROLL PROGRESS, GLASS STATE & ACTIVE SECTION SCROLL SPY
  // ============================================================================
  function initScrollEnhancements() {
    const sectionItems = [];
    if (dom.navItems && dom.navItems.length > 0) {
      dom.navItems.forEach((link) => {
        const href = link.getAttribute('href') || '';
        if (href.startsWith('#')) {
          const sec = document.querySelector(href);
          if (sec) sectionItems.push({ sec, link });
        }
      });
    }

    function onScroll() {
      const scrollTop = window.scrollY || document.documentElement.scrollTop || 0;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? Math.min(100, Math.max(0, (scrollTop / docHeight) * 100)) : 0;

      if (dom.scrollProgress) {
        dom.scrollProgress.style.width = `${pct.toFixed(2)}%`;
      }
      if (dom.header) {
        dom.header.classList.toggle('is-scrolled', scrollTop > 24);
      }

      if (sectionItems.length > 0) {
        const probeY = scrollTop + 140;
        let current = sectionItems[0];
        for (let i = 0; i < sectionItems.length; i++) {
          if (sectionItems[i].sec.offsetTop <= probeY) {
            current = sectionItems[i];
          }
        }
        sectionItems.forEach(({ link }) => {
          link.classList.toggle('is-active', link === current.link);
        });
      }
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // ============================================================================
  // 5. ANIMATED PRACTICE LEDGER STATS & SCROLL REVEAL
  // ============================================================================
  function initAnimatedMetricsAndReveals() {
    const statEls = document.querySelectorAll('.stat-figure[data-count-target]');
    if (statEls.length > 0 && !prefersReducedMotion && 'IntersectionObserver' in window) {
      const statObserver = new IntersectionObserver(
        (entries, obs) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            const el = entry.target;
            obs.unobserve(el);
            animateCounter(el);
          });
        },
        { threshold: 0.35 }
      );
      statEls.forEach((el) => statObserver.observe(el));
    }

    const revealTargets = document.querySelectorAll(
      '.featured-project-spread, .service-list-item, .credential-entry, .leader-text-block'
    );
    if (revealTargets.length > 0 && !prefersReducedMotion && 'IntersectionObserver' in window) {
      const revealObserver = new IntersectionObserver(
        (entries, obs) => {
          entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-visible');
            obs.unobserve(entry.target);
          });
        },
        { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
      );
      revealTargets.forEach((el) => {
        el.classList.add('reveal-ready');
        revealObserver.observe(el);
      });
    }
  }

  function animateCounter(el) {
    const target = parseInt(el.getAttribute('data-count-target') || '0', 10);
    const pad = parseInt(el.getAttribute('data-count-pad') || '0', 10);
    const suffix = el.getAttribute('data-count-suffix') || '';
    if (!target) return;

    const duration = 900;
    const startTime = performance.now();

    function step(now) {
      const progress = Math.min(1, (now - startTime) / duration);
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = Math.round(target * eased);
      const formatted = pad > 0 ? String(current).padStart(pad, '0') : String(current);
      el.textContent = `${formatted}${suffix}`;
      if (progress < 1) {
        requestAnimationFrame(step);
      }
    }
    requestAnimationFrame(step);
  }

  // ============================================================================
  // 6. CONSULTATION BRIEF FORM HANDLER (OPTIONAL IF PRESENT)
  // ============================================================================
  function initForm() {
    if (!dom.consultationBriefForm) return;

    dom.consultationBriefForm.addEventListener('submit', (e) => {
      e.preventDefault();

      const name = (document.getElementById('clientName')?.value || '').trim();
      const contact = (document.getElementById('clientContact')?.value || '').trim();
      const sector = (document.getElementById('projectSector')?.value || '').trim();
      const brief = (document.getElementById('projectBrief')?.value || '').trim();

      if (!name || !contact || !sector || !brief) {
        showFormFeedback('Please complete all four fields before transmitting your brief.', 'error');
        return;
      }

      const subject = encodeURIComponent(`IVY Commission Brief: ${sector} — ${name}`);
      const body = encodeURIComponent(
        `Dear IVY Architecture & Construction Partners,\n\n` +
        `Client Name & Organization: ${name}\n` +
        `Direct Contact: ${contact}\n` +
        `Sector / Typology: ${sector}\n\n` +
        `Project Scope & Target Timeline:\n${brief}\n\n` +
        `---\nTransmitted via IVY Integrated Architecture Portfolio Monograph`
      );

      const mailtoUrl = `mailto:info@ivyconstruction.com?subject=${subject}&body=${body}`;
      showFormFeedback('Brief prepared. Opening executive partner mail client...', 'success');

      setTimeout(() => {
        window.location.href = mailtoUrl;
      }, 600);
    });
  }

  function showFormFeedback(msg, type) {
    if (!dom.formFeedbackBanner) return;
    dom.formFeedbackBanner.textContent = msg;
    dom.formFeedbackBanner.className = `form-feedback-banner ${type}`;
    dom.formFeedbackBanner.style.display = 'block';

    setTimeout(() => {
      if (dom.formFeedbackBanner) {
        dom.formFeedbackBanner.style.display = 'none';
      }
    }, 6000);
  }

  // ============================================================================
  // 7. SMOOTH SCROLLING WITH OFFSET FOR STICKY HEADER & BACK TO TOP
  // ============================================================================
  function initSmoothScroll() {
    const backToTop = document.getElementById('footerBackToTop');
    if (backToTop) {
      backToTop.addEventListener('click', () => {
        window.scrollTo({
          top: 0,
          behavior: prefersReducedMotion ? 'auto' : 'smooth'
        });
      });
    }

    document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
      anchor.addEventListener('click', function (e) {
        const targetId = this.getAttribute('href');
        if (targetId === '#' || targetId === '#main-content') return;
        const targetElement = document.querySelector(targetId);
        if (targetElement) {
          e.preventDefault();
          const headerOffset = 84;
          const elementPosition = targetElement.getBoundingClientRect().top;
          const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

          window.scrollTo({
            top: offsetPosition,
            behavior: prefersReducedMotion ? 'auto' : 'smooth'
          });
        }
      });
    });
  }

  // ============================================================================
  // 8. MOBILE NAVIGATION DRAWER CONTROLLER
  // ============================================================================
  function initMobileNav() {
    const menuBtn = document.getElementById('mobileMenuBtn');
    const drawer = document.getElementById('mobileNavDrawer');
    const closeBtn = document.getElementById('mobileNavClose');
    const backdrop = document.getElementById('mobileNavBackdrop');
    const links = document.querySelectorAll('.mobile-nav-item');

    if (!menuBtn || !drawer) return;

    function openDrawer() {
      drawer.classList.add('open');
      drawer.setAttribute('aria-hidden', 'false');
      menuBtn.setAttribute('aria-expanded', 'true');
      if (backdrop) backdrop.classList.add('open');
      document.body.style.overflow = 'hidden';
    }

    function closeDrawer() {
      if (!drawer.classList.contains('open')) return;
      drawer.classList.remove('open');
      drawer.setAttribute('aria-hidden', 'true');
      menuBtn.setAttribute('aria-expanded', 'false');
      if (backdrop) backdrop.classList.remove('open');
      document.body.style.overflow = '';
    }

    menuBtn.addEventListener('click', openDrawer);
    if (closeBtn) closeBtn.addEventListener('click', closeDrawer);
    if (backdrop) backdrop.addEventListener('click', closeDrawer);

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeDrawer();
    });

    links.forEach((link) => {
      link.addEventListener('click', closeDrawer);
    });
  }

  // ============================================================================
  // 9. HERO INTERACTIVE ARCHITECTURAL SHOWCASE & PARALLAX CONTROLLER
  // ============================================================================
  function initHeroShowcase() {
    const heroSection = document.getElementById('hero');
    const imageWrap = document.getElementById('heroImageWrap');
    const slides = Array.from(document.querySelectorAll('.hero-slide'));
    const tabs = Array.from(document.querySelectorAll('.hero-plate-tab'));
    const dock = document.getElementById('heroPlateDock');
    const codeEl = document.getElementById('heroPlateCode');
    const titleEl = document.getElementById('heroPlateTitle');
    const dossierLinkEl = document.getElementById('heroPlateDossierLink');

    if (!heroSection || slides.length === 0 || tabs.length === 0) return;

    let activeIndex = 0;
    let isPaused = false;
    let isHeroVisible = true;
    let cycleTimer = null;
    const CYCLE_MS = 6500;

    function restartProgress(tabEl) {
      const bar = tabEl.querySelector('.plate-tab-progress');
      if (!bar) return;
      bar.style.animation = 'none';
      void bar.offsetWidth;
      bar.style.animation = '';
    }

    function selectSlide(nextIndex, isUserAction) {
      const normalized = ((nextIndex % slides.length) + slides.length) % slides.length;
      if (normalized === activeIndex && !isUserAction) return;

      activeIndex = normalized;

      slides.forEach((slide, i) => {
        slide.classList.toggle('is-active', i === activeIndex);
      });

      tabs.forEach((tab, i) => {
        const isCurrent = i === activeIndex;
        tab.classList.toggle('is-active', isCurrent);
        tab.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
        if (isCurrent) {
          restartProgress(tab);
          if (codeEl && tab.dataset.code) codeEl.textContent = tab.dataset.code;
          if (titleEl && tab.dataset.fullTitle) titleEl.textContent = tab.dataset.fullTitle;
          if (dossierLinkEl && tab.dataset.href) dossierLinkEl.setAttribute('href', tab.dataset.href);
        }
      });

      scheduleNext();
    }

    function scheduleNext() {
      if (cycleTimer) {
        clearTimeout(cycleTimer);
        cycleTimer = null;
      }
      if (prefersReducedMotion || isPaused || !isHeroVisible || document.hidden) return;
      cycleTimer = setTimeout(() => {
        selectSlide(activeIndex + 1, false);
      }, CYCLE_MS);
    }

    function setPaused(paused) {
      isPaused = paused;
      if (dock) dock.classList.toggle('is-paused', paused);
      if (paused) {
        if (cycleTimer) {
          clearTimeout(cycleTimer);
          cycleTimer = null;
        }
      } else {
        restartProgress(tabs[activeIndex]);
        scheduleNext();
      }
    }

    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => {
        selectSlide(index, true);
      });

      tab.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowRight') {
          e.preventDefault();
          const next = (index + 1) % tabs.length;
          tabs[next].focus();
          selectSlide(next, true);
        } else if (e.key === 'ArrowLeft') {
          e.preventDefault();
          const prev = (index - 1 + tabs.length) % tabs.length;
          tabs[prev].focus();
          selectSlide(prev, true);
        }
      });
    });

    if (dock) {
      dock.addEventListener('mouseenter', () => setPaused(true));
      dock.addEventListener('mouseleave', () => setPaused(false));
      dock.addEventListener('focusin', () => setPaused(true));
      dock.addEventListener('focusout', (e) => {
        if (!dock.contains(e.relatedTarget)) {
          setPaused(false);
        }
      });
    }

    if ('IntersectionObserver' in window) {
      const heroObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            isHeroVisible = entry.isIntersecting;
            if (isHeroVisible && !isPaused) {
              scheduleNext();
            } else if (!isHeroVisible && cycleTimer) {
              clearTimeout(cycleTimer);
              cycleTimer = null;
            }
          });
        },
        { threshold: 0.15 }
      );
      heroObserver.observe(heroSection);
    }

    document.addEventListener('visibilitychange', () => {
      if (document.hidden && cycleTimer) {
        clearTimeout(cycleTimer);
        cycleTimer = null;
      } else if (!document.hidden && !isPaused && isHeroVisible) {
        scheduleNext();
      }
    });

    // Subtle smoothed cursor elevation parallax + drafting grid spotlight on desktop
    const canFineHover = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    if (imageWrap && canFineHover && !prefersReducedMotion) {
      let targetX = 0;
      let targetY = 0;
      let currentX = 0;
      let currentY = 0;
      let rafId = null;

      function tickParallax() {
        currentX += (targetX - currentX) * 0.08;
        currentY += (targetY - currentY) * 0.08;
        imageWrap.style.setProperty('--px', `${currentX.toFixed(2)}px`);
        imageWrap.style.setProperty('--py', `${currentY.toFixed(2)}px`);

        if (Math.abs(targetX - currentX) > 0.05 || Math.abs(targetY - currentY) > 0.05) {
          rafId = requestAnimationFrame(tickParallax);
        } else {
          rafId = null;
        }
      }

      heroSection.addEventListener('mousemove', (e) => {
        const rect = heroSection.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const normX = (e.clientX - rect.left) / rect.width - 0.5;
        const normY = (e.clientY - rect.top) / rect.height - 0.5;
        targetX = -normX * 18;
        targetY = -normY * 12;

        imageWrap.style.setProperty('--mx', `${((e.clientX - rect.left) / rect.width * 100).toFixed(1)}%`);
        imageWrap.style.setProperty('--my', `${((e.clientY - rect.top) / rect.height * 100).toFixed(1)}%`);

        if (!rafId) rafId = requestAnimationFrame(tickParallax);
      });

      heroSection.addEventListener('mouseleave', () => {
        targetX = 0;
        targetY = 0;
        imageWrap.style.setProperty('--mx', '68%');
        imageWrap.style.setProperty('--my', '45%');
        if (!rafId) rafId = requestAnimationFrame(tickParallax);
      });
    }

    scheduleNext();
  }

  // Initialize all controllers on DOM ready
  document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    initHeroShowcase();
    initCardGrid();
    initLightbox();
    initScrollEnhancements();
    initAnimatedMetricsAndReveals();
    initForm();
    initSmoothScroll();
    initMobileNav();
  });
})();
