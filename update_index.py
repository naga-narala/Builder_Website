new_body = '''<body>
<a href="#mainContent" class="skip-link">Skip to content</a>

<!-- NAV -->
<nav class="nav" id="mainNav">
  <a href="/" class="nav-logo">Stellar <span>Homes Group</span></a>
  <ul class="nav-links">
    <li><a href="#services">Services</a></li>
    <li><a href="#projects">Projects</a></li>
    <li><a href="#process">Our Process</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
  <a href="#contact" class="btn btn-gold" style="display:none" id="navCta">Get a Quote</a>
  <button type="button" class="nav-mob-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobNav">
    <span></span><span></span><span></span>
  </button>
</nav>

<!-- MOBILE NAV -->
<div class="mob-nav" id="mobNav" role="dialog" aria-modal="true" aria-label="Navigation menu">
  <button class="mob-nav-close" id="mobNavClose" aria-label="Close menu">&#x2715;</button>
  <ul class="mob-nav-links">
    <li><a href="#services">Services</a></li>
    <li><a href="#projects">Projects</a></li>
    <li><a href="#process">Our Process</a></li>
    <li><a href="#contact">Contact</a></li>
  </ul>
  <div class="mob-nav-bottom">
    <a href="#contact" class="btn btn-gold" style="width:100%;max-width:320px">Get a Quote</a>
  </div>
</div>

<!-- HERO -->
<main id="mainContent">
<section class="hero" id="hero">
  <img src="/Hero.jpg" alt="Stellar Homes Group — quality construction across Melbourne" class="hero-bg" fetchpriority="high" decoding="async">
  <div class="hero-overlay"></div>
  <div class="hero-content">
    <div class="eyebrow" data-a>Custom Builders &middot; Melbourne</div>
    <h1 data-a data-d="1">
      Building <em>Excellence</em>,<br>
      Delivering <em>Dreams</em>.
    </h1>
    <p class="hero-sub" data-a data-d="2">From single-storey homes to commercial fit-outs and full renovations &mdash; Stellar Homes Group delivers quality construction across every sector.</p>
    <div class="hero-actions" data-a data-d="3">
      <a href="#services" class="btn btn-gold">Explore Our Services</a>
      <a href="#projects" class="btn btn-ghost">View Our Projects</a>
    </div>
  </div>
  <div class="hero-scroll" aria-hidden="true">
    <span>Scroll</span>
    <div class="scroll-line"></div>
  </div>
</section>

<!-- STATS BAR -->
<section class="stats-bar" aria-label="Company statistics">
  <div class="stats-grid">
    <div class="stat-item" data-a>
      <span class="stat-number">500<sup>+</sup></span>
      <span class="stat-label">Projects Completed</span>
    </div>
    <div class="stat-item" data-a data-d="1">
      <span class="stat-number">20<sup>+</sup></span>
      <span class="stat-label">Years Experience</span>
    </div>
    <div class="stat-item" data-a data-d="2">
      <span class="stat-number">3</span>
      <span class="stat-label">Service Areas</span>
    </div>
    <div class="stat-item" data-a data-d="3">
      <span class="stat-number">100<sup>%</sup></span>
      <span class="stat-label">Licensed &amp; Insured</span>
    </div>
  </div>
</section>

<div class="divider"></div>

<!-- SERVICES -->
<section class="section services" id="services">
  <div class="services-header">
    <div>
      <div class="section-label" data-a>What We Build</div>
      <h2 class="section-heading" style="margin-bottom:0" data-a data-d="1">Our <em>Services</em></h2>
    </div>
    <div class="filter-tabs" role="tablist" id="serviceTabs">
      <button class="filter-tab active" data-tab="residential" role="tab" aria-selected="true">Residential</button>
      <button class="filter-tab" data-tab="commercial" role="tab" aria-selected="false">Commercial</button>
      <button class="filter-tab" data-tab="renovation" role="tab" aria-selected="false">Renovation</button>
    </div>
  </div>

  <!-- Residential Panel -->
  <div class="services-panel active" id="panel-residential" role="tabpanel">
    <p class="services-intro" data-a>We specialise in building quality homes tailored to your lifestyle and block. From first homes to luxury custom builds, we deliver across every residential category.</p>
    <div class="service-cards">
      <div class="service-card" data-a>
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
        </div>
        <div class="service-card-title">Single Storey</div>
        <div class="service-card-desc">Intelligently designed single-level homes that maximise living space. Perfect for families, downsizers, and first home buyers.</div>
      </div>
      <div class="service-card" data-a data-d="1">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="12" width="18" height="10" rx="1"/><rect x="5" y="4" width="14" height="10" rx="1"/><line x1="9" y1="4" x2="9" y2="14"/><line x1="15" y1="4" x2="15" y2="14"/></svg>
        </div>
        <div class="service-card-title">Double Storey</div>
        <div class="service-card-desc">Elegant two-level homes that make the most of your block. Spacious, versatile, and designed for modern family living.</div>
      </div>
      <div class="service-card" data-a data-d="2">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M1 9l4-4 4 4V21H1z"/><path d="M9 9l4-4 4 4V21H9z"/><line x1="17" y1="21" x2="23" y2="21"/><line x1="17" y1="9" x2="17" y2="21"/></svg>
        </div>
        <div class="service-card-title">Multi Units</div>
        <div class="service-card-desc">From dual occupancies to larger multi-unit developments, we deliver high-quality builds that maximise your land&apos;s potential.</div>
      </div>
      <div class="service-card" data-a data-d="3">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20h20"/><path d="M4 20V10l4-6h8l4 6v10"/><line x1="9" y1="20" x2="9" y2="14"/><line x1="15" y1="20" x2="15" y2="14"/><line x1="9" y1="14" x2="15" y2="14"/></svg>
        </div>
        <div class="service-card-title">Town Houses</div>
        <div class="service-card-desc">Contemporary town house builds combining smart layouts, premium finishes, and strong investment appeal in sought-after locations.</div>
      </div>
    </div>
  </div>

  <!-- Commercial Panel -->
  <div class="services-panel" id="panel-commercial" role="tabpanel">
    <p class="services-intro" data-a>Our commercial division brings the same rigour and attention to detail to purpose-built facilities. We understand the functional demands of commercial builds and deliver to spec, on schedule.</p>
    <div class="service-cards">
      <div class="service-card" data-a>
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="7" r="4"/><path d="M3 21v-2a4 4 0 014-4h4a4 4 0 014 4v2"/><path d="M16 3.13a4 4 0 010 7.75"/><path d="M21 21v-2a4 4 0 00-3-3.87"/></svg>
        </div>
        <div class="service-card-title">Child Care Centres</div>
        <div class="service-card-desc">Purpose-built child care facilities designed to meet regulatory requirements and create safe, engaging environments for children.</div>
      </div>
      <div class="service-card" data-a data-d="1">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 8v8"/><path d="M8 12h8"/></svg>
        </div>
        <div class="service-card-title">Medical Centres</div>
        <div class="service-card-desc">Specialist medical and healthcare facility construction compliant with all relevant codes &mdash; from GP clinics to allied health hubs.</div>
      </div>
      <div class="service-card" data-a data-d="2">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="1"/><path d="M16 7V5a2 2 0 00-4 0v2"/><path d="M2 11h20"/></svg>
        </div>
        <div class="service-card-title">Warehouses</div>
        <div class="service-card-desc">Industrial and storage facilities built for functionality and durability. Clear-span designs, high clearances, and efficient workflow layouts.</div>
      </div>
      <div class="service-card" data-a data-d="3">
        <div class="service-card-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><rect x="9" y="12" width="6" height="9"/><rect x="10" y="6" width="4" height="4" rx=".5"/></svg>
        </div>
        <div class="service-card-title">Shop Fitting</div>
        <div class="service-card-desc">End-to-end retail fit-outs and shopfront construction. We work with brand guidelines to deliver commercial spaces that perform and impress.</div>
      </div>
    </div>
  </div>

  <!-- Renovation Panel -->
  <div class="services-panel" id="panel-renovation" role="tabpanel">
    <div class="reno-block">
      <div data-a>
        <div class="section-label">Renovation &amp; Extensions</div>
        <h3 class="section-heading" style="font-size:clamp(28px,3vw,42px)">Transform Your<br><em>Existing Space</em></h3>
        <p style="font-size:16px;font-weight:300;color:var(--stone);line-height:1.75;max-width:480px">Whether it&apos;s a single room refresh or a whole-home transformation, we bring the same quality and professionalism to every renovation project.</p>
        <div class="reno-features">
          <div class="reno-feature">Full home renovations &amp; extensions</div>
          <div class="reno-feature">Kitchen &amp; bathroom upgrades</div>
          <div class="reno-feature">Second storey additions</div>
          <div class="reno-feature">Structural alterations &amp; knockdown rebuild</div>
          <div class="reno-feature">Commercial fit-out upgrades</div>
        </div>
        <a href="#contact" class="btn btn-gold">Discuss Your Renovation</a>
      </div>
      <div class="reno-img" data-a data-d="1" aria-hidden="true">
        <svg width="120" height="100" viewBox="0 0 120 100" fill="none" opacity="0.15">
          <rect x="10" y="35" width="100" height="55" fill="white"/>
          <polygon points="10,35 60,8 110,35" fill="white"/>
          <rect x="18" y="55" width="22" height="35" fill="#0A0A0A"/>
          <rect x="55" y="52" width="30" height="20" fill="#0A0A0A"/>
          <path d="M88 42 L95 35 L102 42" stroke="#C9A84C" stroke-width="2" fill="none"/>
          <path d="M95 35 L95 55" stroke="#C9A84C" stroke-width="2"/>
        </svg>
      </div>
    </div>
  </div>
</section>

<div class="divider"></div>

<!-- PROJECTS -->
<section class="section projects" id="projects">
  <div class="projects-header">
    <div>
      <div class="section-label" data-a>Our Work</div>
      <h2 class="section-heading" style="margin-bottom:0" data-a data-d="1">Our Work. <em>Your Inspiration.</em></h2>
    </div>
    <div class="filter-tabs" role="tablist" id="projectTabs">
      <button class="filter-tab active" data-filter="all" role="tab">All</button>
      <button class="filter-tab" data-filter="residential" role="tab">Residential</button>
      <button class="filter-tab" data-filter="commercial" role="tab">Commercial</button>
      <button class="filter-tab" data-filter="renovation" role="tab">Renovation</button>
    </div>
  </div>
  <div class="projects-grid" id="projectsGrid">

    <!-- Residential 1 -->
    <article class="project-card" data-cat="residential">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#2D2D2F,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="90" height="70" viewBox="0 0 90 70" fill="none" opacity="0.2">
            <rect x="5" y="26" width="80" height="39" fill="white"/>
            <polygon points="5,26 45,6 85,26" fill="white"/>
            <rect x="14" y="42" width="16" height="23" fill="#0A0A0A"/>
            <rect x="48" y="40" width="24" height="14" fill="#0A0A0A"/>
          </svg>
        </div>
        <span class="project-cat-badge">Residential</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">The Oakwood Residence</div>
        <div class="project-location">Tarneit, VIC</div>
        <div class="project-desc">Custom 4-bedroom single storey home with alfresco entertaining and double garage.</div>
      </div>
    </article>

    <!-- Residential 2 -->
    <article class="project-card" data-cat="residential">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#23201C,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="80" height="90" viewBox="0 0 80 90" fill="none" opacity="0.2">
            <rect x="5" y="46" width="70" height="39" fill="white"/>
            <rect x="10" y="20" width="60" height="28" fill="white" opacity="0.7"/>
            <polygon points="10,20 40,6 70,20" fill="white" opacity="0.5"/>
            <rect x="14" y="60" width="14" height="25" fill="#0A0A0A"/>
            <rect x="42" y="58" width="20" height="14" fill="#0A0A0A"/>
            <rect x="20" y="30" width="16" height="10" fill="#0A0A0A"/>
          </svg>
        </div>
        <span class="project-cat-badge">Residential</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">Meridian Double Storey</div>
        <div class="project-location">Point Cook, VIC</div>
        <div class="project-desc">5-bedroom double storey family home with home theatre, butler&apos;s pantry, and rooftop terrace.</div>
      </div>
    </article>

    <!-- Commercial 1 -->
    <article class="project-card" data-cat="commercial">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#1E1C2A,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="90" height="70" viewBox="0 0 90 70" fill="none" opacity="0.2">
            <rect x="5" y="18" width="80" height="47" fill="white"/>
            <rect x="12" y="28" width="16" height="12" fill="#0A0A0A"/>
            <rect x="36" y="28" width="16" height="12" fill="#0A0A0A"/>
            <rect x="60" y="28" width="16" height="12" fill="#0A0A0A"/>
            <rect x="12" y="46" width="16" height="12" fill="#0A0A0A"/>
            <rect x="36" y="46" width="16" height="12" fill="#0A0A0A"/>
            <rect x="60" y="46" width="16" height="12" fill="#0A0A0A"/>
            <rect x="30" y="10" width="30" height="10" rx="1" fill="white" opacity="0.5"/>
          </svg>
        </div>
        <span class="project-cat-badge">Commercial</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">Sunrise Child Care Centre</div>
        <div class="project-location">Werribee, VIC</div>
        <div class="project-desc">80-place purpose-built child care facility meeting all DET and planning requirements.</div>
      </div>
    </article>

    <!-- Commercial 2 -->
    <article class="project-card" data-cat="commercial">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#1C201A,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="100" height="60" viewBox="0 0 100 60" fill="none" opacity="0.2">
            <rect x="5" y="14" width="90" height="42" fill="white"/>
            <rect x="5" y="8" width="90" height="8" fill="white" opacity="0.4"/>
            <rect x="10" y="28" width="36" height="28" fill="#0A0A0A"/>
            <rect x="52" y="28" width="36" height="28" fill="#0A0A0A"/>
            <line x1="5" y1="22" x2="95" y2="22" stroke="#C9A84C" stroke-width="1" opacity="0.5"/>
          </svg>
        </div>
        <span class="project-cat-badge">Commercial</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">Bayside Medical Hub</div>
        <div class="project-location">Williamstown, VIC</div>
        <div class="project-desc">Multi-tenancy medical centre with 12 consulting suites, reception, and patient waiting areas.</div>
      </div>
    </article>

    <!-- Renovation 1 -->
    <article class="project-card" data-cat="renovation">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#201C18,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="100" height="70" viewBox="0 0 100 70" fill="none" opacity="0.2">
            <rect x="5" y="24" width="42" height="42" fill="white" opacity="0.5"/>
            <rect x="53" y="14" width="42" height="52" fill="white"/>
            <polygon points="53,14 74,4 95,14" fill="white" opacity="0.7"/>
            <line x1="48" y1="35" x2="58" y2="35" stroke="#C9A84C" stroke-width="2"/>
            <path d="M53 30 L60 35 L53 40" stroke="#C9A84C" stroke-width="2" fill="none"/>
          </svg>
        </div>
        <span class="project-cat-badge">Renovation</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">Elwood Whole-Home Renovation</div>
        <div class="project-location">Elwood, VIC</div>
        <div class="project-desc">Complete internal and external renovation of a 1960s home &mdash; new layout, finishes, and a rear extension.</div>
      </div>
    </article>

    <!-- Renovation 2 -->
    <article class="project-card" data-cat="renovation">
      <div class="card-img-wrap">
        <div style="width:100%;height:100%;background:linear-gradient(135deg,#1a1a24,#1C1C1E);position:absolute;inset:0;display:flex;align-items:center;justify-content:center" aria-hidden="true">
          <svg width="100" height="80" viewBox="0 0 100 80" fill="none" opacity="0.2">
            <rect x="5" y="35" width="90" height="40" fill="white"/>
            <rect x="10" y="15" width="55" height="22" fill="white" opacity="0.6"/>
            <polygon points="10,15 37,4 65,15" fill="white" opacity="0.4"/>
            <rect x="70" y="22" width="20" height="15" fill="white" opacity="0.9"/>
            <rect x="15" y="50" width="18" height="25" fill="#0A0A0A"/>
            <rect x="44" y="48" width="22" height="14" fill="#0A0A0A"/>
          </svg>
        </div>
        <span class="project-cat-badge">Renovation</span>
        <div class="card-hover-overlay"><span class="card-hover-label">View Project</span></div>
      </div>
      <div class="project-card-body">
        <div class="project-title">Hawthorn Second Storey Addition</div>
        <div class="project-location">Hawthorn, VIC</div>
        <div class="project-desc">Second storey addition adding 3 bedrooms and 2 bathrooms to an existing single-level property.</div>
      </div>
    </article>

  </div>
  <div class="projects-footer" data-a>
    <a href="#contact" class="btn btn-outline" style="padding:15px 40px;font-size:12px">Discuss Your Project</a>
  </div>
</section>

<!-- TESTIMONIALS -->
<section class="section testimonials">
  <div style="text-align:center;max-width:480px;margin:0 auto 0">
    <div class="section-label" style="justify-content:center" data-a>What Our Clients Say</div>
    <h2 class="section-heading" data-a data-d="1" style="color:var(--black)">Built on<br><em style="color:var(--gold-muted)">Trust</em></h2>
  </div>
  <div class="testi-grid">
    <blockquote class="testi-card" data-a>
      <div class="testi-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
      <p class="testi-text">&ldquo;The whole process was incredibly smooth. From the first meeting to handover, the team kept us informed every step of the way. Our home is exactly what we dreamed of.&rdquo;</p>
      <footer class="testi-author">
        <div class="author-avatar">PK</div>
        <div>
          <div class="author-name">Priya &amp; Kumar S.</div>
          <div class="author-location">Tarneit &middot; 2024</div>
        </div>
      </footer>
    </blockquote>
    <blockquote class="testi-card" data-a data-d="1">
      <div class="testi-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
      <p class="testi-text">&ldquo;We needed a child care centre built to strict specifications and a tight deadline. Stellar Homes delivered on both counts &mdash; professional, communicative, and zero surprises.&rdquo;</p>
      <footer class="testi-author">
        <div class="author-avatar">MT</div>
        <div>
          <div class="author-name">Marcus T.</div>
          <div class="author-location">Werribee &middot; 2024</div>
        </div>
      </footer>
    </blockquote>
    <blockquote class="testi-card" data-a data-d="2">
      <div class="testi-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>
      <p class="testi-text">&ldquo;Our renovation transformed our 1980s home into something we&apos;re genuinely proud of. Transparent pricing, no variations, and they finished on time. Absolutely outstanding.&rdquo;</p>
      <footer class="testi-author">
        <div class="author-avatar">AS</div>
        <div>
          <div class="author-name">Anna &amp; Simon R.</div>
          <div class="author-location">Hawthorn &middot; 2025</div>
        </div>
      </footer>
    </blockquote>
  </div>
</section>

<!-- PROCESS -->
<section class="section process" id="process">
  <div style="text-align:center;max-width:600px;margin:0 auto 0">
    <div class="section-label" style="justify-content:center" data-a>How It Works</div>
    <h2 class="section-heading" data-a data-d="1" style="color:var(--black)">Your Journey to a<br><em style="color:var(--gold-muted)">Stellar Build</em></h2>
    <p class="section-sub" style="margin:0 auto;color:#5A5446" data-a data-d="2">A clear, supported process from first conversation to keys in hand.</p>
  </div>
  <div class="process-steps">
    <div class="process-step" data-a>
      <div class="step-number">01</div>
      <div class="step-title">Consultation</div>
      <p class="step-desc">We start by listening. Tell us about your vision, budget, and goals &mdash; whether it&apos;s a home, a commercial build, or a renovation.</p>
    </div>
    <div class="process-step" data-a data-d="1">
      <div class="step-number">02</div>
      <div class="step-title">Design &amp; Quote</div>
      <p class="step-desc">Our team creates tailored designs and delivers a transparent, fixed-price quote. No hidden costs, no surprises.</p>
    </div>
    <div class="process-step" data-a data-d="2">
      <div class="step-number">03</div>
      <div class="step-title">Permits &amp; Approval</div>
      <p class="step-desc">We handle all council permits, planning approvals, and engineering &mdash; keeping you updated every step of the way.</p>
    </div>
    <div class="process-step" data-a data-d="3">
      <div class="step-number">04</div>
      <div class="step-title">Construction</div>
      <p class="step-desc">Your build begins with a dedicated site manager overseeing quality, safety, and schedule from first slab to final fit-out.</p>
    </div>
    <div class="process-step" data-a data-d="4">
      <div class="step-number">05</div>
      <div class="step-title">Handover</div>
      <p class="step-desc">A thorough pre-handover inspection, full documentation, and the keys to your completed build &mdash; right on schedule.</p>
    </div>
  </div>
</section>

<!-- CONTACT -->
<section class="section contact-section" id="contact">
  <div style="max-width:560px">
    <div class="section-label" data-a>Get in Touch</div>
    <h2 class="section-heading" data-a data-d="1">Let&apos;s Start<br><em>Building Together</em></h2>
    <p class="section-sub" data-a data-d="2">Tell us about your project and one of our specialists will be in touch shortly.</p>
  </div>
  <div class="contact-grid">
    <div class="contact-info" data-a>
      <div class="contact-info-item">
        <div class="contact-info-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07A19.5 19.5 0 013.07 9.81 19.79 19.79 0 01.1 1.18 2 2 0 012.1 0h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L6.09 7.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 14.92z"/></svg>
        </div>
        <div>
          <div class="contact-info-label">Phone</div>
          <div class="contact-info-value">Coming soon</div>
        </div>
      </div>
      <div class="contact-info-item">
        <div class="contact-info-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
        </div>
        <div>
          <div class="contact-info-label">Email</div>
          <div class="contact-info-value">Coming soon</div>
        </div>
      </div>
      <div class="contact-info-item">
        <div class="contact-info-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>
        </div>
        <div>
          <div class="contact-info-label">Location</div>
          <div class="contact-info-value">Melbourne, VIC</div>
        </div>
      </div>
    </div>
    <form class="contact-form" id="contactForm" novalidate>
      <div class="form-row">
        <div class="form-group">
          <label class="form-label" for="fname">Full Name</label>
          <input class="form-input" type="text" id="fname" name="name" placeholder="Your full name" autocomplete="name" required>
        </div>
        <div class="form-group">
          <label class="form-label" for="femail">Email Address</label>
          <input class="form-input" type="email" id="femail" name="email" placeholder="your@email.com" autocomplete="email" required>
        </div>
      </div>
      <div class="form-row">
        <div class="form-group">
          <label class="form-label" for="fphone">Phone Number</label>
          <input class="form-input" type="tel" id="fphone" name="phone" placeholder="04XX XXX XXX" autocomplete="tel">
        </div>
        <div class="form-group">
          <label class="form-label" for="fservice">Service Type</label>
          <select class="form-select" id="fservice" name="service">
            <option value="" disabled selected>Select a service</option>
            <option value="residential-single">Residential &mdash; Single Storey</option>
            <option value="residential-double">Residential &mdash; Double Storey</option>
            <option value="residential-multi">Residential &mdash; Multi Units</option>
            <option value="residential-townhouse">Residential &mdash; Town Houses</option>
            <option value="commercial-childcare">Commercial &mdash; Child Care Centre</option>
            <option value="commercial-medical">Commercial &mdash; Medical Centre</option>
            <option value="commercial-warehouse">Commercial &mdash; Warehouse</option>
            <option value="commercial-shopfit">Commercial &mdash; Shop Fitting</option>
            <option value="renovation">Renovation / Extension</option>
            <option value="other">Other / Not Sure</option>
          </select>
        </div>
      </div>
      <div class="form-group">
        <label class="form-label" for="fmessage">Message</label>
        <textarea class="form-textarea" id="fmessage" name="message" placeholder="Tell us about your project &mdash; location, size, timeline, and anything else you&apos;d like us to know."></textarea>
      </div>
      <div>
        <button type="submit" class="btn btn-gold" style="padding:15px 40px;font-size:12px">Send Enquiry</button>
      </div>
    </form>
  </div>
</section>
</main>

<!-- FOOTER -->
<footer class="footer">
  <div class="footer-main">
    <div class="footer-brand">
      <a href="/" class="nav-logo" style="font-size:18px;margin-bottom:16px;display:block">Stellar <span>Homes Group</span></a>
      <p class="footer-tagline">Quality construction,<br>trusted relationships.</p>
      <div class="footer-social">
        <a href="#" class="social-btn" aria-label="Facebook">f</a>
        <a href="#" class="social-btn" aria-label="Instagram">in</a>
        <a href="#" class="social-btn" aria-label="LinkedIn">li</a>
      </div>
    </div>
    <div class="footer-links">
      <div class="footer-col">
        <div class="footer-col-title">Services</div>
        <ul>
          <li><a href="#services">Residential</a></li>
          <li><a href="#services">Commercial</a></li>
          <li><a href="#services">Renovation</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">Residential</div>
        <ul>
          <li><a href="#services">Single Storey</a></li>
          <li><a href="#services">Double Storey</a></li>
          <li><a href="#services">Multi Units</a></li>
          <li><a href="#services">Town Houses</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">Commercial</div>
        <ul>
          <li><a href="#services">Child Care</a></li>
          <li><a href="#services">Medical Centre</a></li>
          <li><a href="#services">Warehouse</a></li>
          <li><a href="#services">Shop Fitting</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">Company</div>
        <ul>
          <li><a href="#process">Our Process</a></li>
          <li><a href="#projects">Projects</a></li>
          <li><a href="#contact">Contact Us</a></li>
          <li><a href="#">Privacy Policy</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <p class="footer-copy">&copy; 2026 Stellar Homes Group Pty Ltd &middot; Registered Building Practitioner</p>
    <div class="footer-legal">
      <a href="#">Privacy Policy</a>
      <a href="#">Terms of Use</a>
      <a href="#">Disclaimer</a>
    </div>
  </div>
</footer>

<script>
// Nav scroll — show CTA on desktop when scrolled
const nav = document.getElementById('mainNav');
const navCta = document.getElementById('navCta');
function handleScroll(){
  const s = window.scrollY > 60;
  nav.classList.toggle('scrolled', s);
  if(navCta) navCta.style.display = (s && window.innerWidth > 960) ? 'inline-flex' : 'none';
}
window.addEventListener('scroll', handleScroll, {passive:true});
window.addEventListener('resize', handleScroll, {passive:true});
handleScroll();

// Mobile nav
const toggle = document.getElementById('navToggle');
const mobNav = document.getElementById('mobNav');
const mobClose = document.getElementById('mobNavClose');

function openMobNav(){
  if(!mobNav || !toggle) return;
  mobNav.classList.add('open');
  toggle.classList.add('is-open');
  toggle.setAttribute('aria-expanded', 'true');
  toggle.setAttribute('aria-label', 'Close menu');
  document.body.style.overflow = 'hidden';
}
function closeMobNav(){
  if(!mobNav || !toggle) return;
  mobNav.classList.remove('open');
  toggle.classList.remove('is-open');
  toggle.setAttribute('aria-expanded', 'false');
  toggle.setAttribute('aria-label', 'Open menu');
  document.body.style.overflow = '';
}

if(toggle && mobNav && mobClose){
  toggle.addEventListener('click', () => {
    mobNav.classList.contains('open') ? closeMobNav() : openMobNav();
  });
  mobClose.addEventListener('click', closeMobNav);
  mobNav.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMobNav));
  mobNav.addEventListener('click', (e) => { if(e.target === mobNav) closeMobNav(); });
}

// Scroll animations
if('IntersectionObserver' in window){
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(e => { if(e.isIntersecting){ e.target.classList.add('vis'); obs.unobserve(e.target); }});
  }, {threshold: 0.12});
  document.querySelectorAll('[data-a]').forEach(el => obs.observe(el));
} else {
  document.querySelectorAll('[data-a]').forEach(el => el.classList.add('vis'));
}

// Services tab switching
const serviceTabs = document.getElementById('serviceTabs');
if(serviceTabs){
  serviceTabs.querySelectorAll('.filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      const target = tab.dataset.tab;
      serviceTabs.querySelectorAll('.filter-tab').forEach(t => {
        t.classList.remove('active');
        t.setAttribute('aria-selected', 'false');
      });
      tab.classList.add('active');
      tab.setAttribute('aria-selected', 'true');
      document.querySelectorAll('.services-panel').forEach(p => p.classList.remove('active'));
      const panel = document.getElementById('panel-' + target);
      if(panel) panel.classList.add('active');
    });
  });
}

// Project filters
const projectTabs = document.getElementById('projectTabs');
if(projectTabs){
  projectTabs.querySelectorAll('.filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      const filter = tab.dataset.filter;
      document.querySelectorAll('.project-card').forEach(card => {
        const show = filter === 'all' || card.dataset.cat === filter;
        card.style.display = show ? 'block' : 'none';
      });
      projectTabs.querySelectorAll('.filter-tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
    });
  });
}

// Hero entry animations
document.querySelectorAll('.hero [data-a]').forEach((el, i) => {
  setTimeout(() => el.classList.add('vis'), 200 + i * 120);
});
</script>
</body>
</html>'''

import os

# Find the file, as it might not be in the exact path given
target_path = 'index.html'
if not os.path.exists(target_path):
    # Try looking for it in the current directory or nearby
    for root, dirs, files in os.walk('.'):
        if 'index.html' in files:
            target_path = os.path.join(root, 'index.html')
            break

with open(target_path, 'r', encoding='utf-8') as f:
    content = f.read()

body_start = content.find('<body>')
if body_start == -1:
    print('ERROR: <body> not found')
else:
    new_content = content[:body_start] + new_body
    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f'Success! File written: {target_path}. Length: {len(new_content)} chars')
    print(f'Body replaced from position {body_start}')
