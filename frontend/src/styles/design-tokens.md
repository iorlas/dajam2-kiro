# Design Tokens - Landing Page Redesign

This document outlines the design tokens and utility classes available for the landing page redesign.

## Color Palette

### Primary Colors (Automotive Blue)
- `primary-50`: #eff6ff - Light backgrounds
- `primary-100`: #dbeafe - Subtle accents
- `primary-500`: #3b82f6 - Primary brand color
- `primary-600`: #2563eb - Hover states
- `primary-700`: #1d4ed8 - Active states

### Secondary Colors (Energy Orange)
- `secondary-400`: #fb923c - Fuel/energy accents
- `secondary-500`: #f97316 - Call-to-action highlights
- `secondary-600`: #ea580c - Hover states

### Success/Trust Colors
- `success-50`: #dcfce7 - Trust section backgrounds
- `success-100`: #bbf7d0 - Trust badges
- `success-500`: #10b981 - Trust indicators
- `success-600`: #059669 - Trust icons

### Neutral Colors
- `neutral-50`: #f9fafb - Light backgrounds
- `neutral-100`: #f3f4f6 - Card backgrounds
- `neutral-600`: #4b5563 - Body text
- `neutral-900`: #111827 - Headings

## Typography Scale

### Display Text
- `text-hero`: 3.5rem (56px) - Main hero headlines
- `text-display`: 3rem (48px) - Large display text
- `text-section`: 2.25rem (36px) - Section headings
- `text-feature`: 1.5rem (24px) - Feature titles

### Body Text
- `text-lead`: 1.25rem (20px) - Hero subtext, important descriptions
- `text-body`: 1rem (16px) - Regular body text
- `text-body-sm`: 0.875rem (14px) - Small body text
- `text-caption`: 0.75rem (12px) - Captions, labels

### Responsive Typography
- `text-hero-responsive`: Scales from 2.5rem to 3.5rem
- `text-section-responsive`: Scales from 1.75rem to 2.25rem

## Spacing System

### Design System Scale
- `xs`: 0.5rem (8px) - Small gaps
- `sm`: 1rem (16px) - Component spacing
- `md`: 1.5rem (24px) - Section spacing
- `lg`: 3rem (48px) - Large section gaps
- `xl`: 4rem (64px) - Major section breaks
- `2xl`: 6rem (96px) - Hero section spacing
- `3xl`: 8rem (128px) - Maximum section spacing

## Component Classes

### Buttons
- `.btn-primary` - Primary CTA button (orange)
- `.btn-secondary` - Secondary button (outlined)
- `.btn-ghost` - Ghost button (minimal styling)

### Cards
- `.card` - Basic card styling
- `.card-hover` - Card with hover effects
- `.card-feature` - Feature card with enhanced styling

### Sections
- `.section` - Standard section padding
- `.section-large` - Large section padding
- `.section-dark` - Dark background section
- `.section-light` - Light background section
- `.section-trust` - Trust section with green background

### Containers
- `.container-landing` - Max-width container for landing page
- `.container-content` - Content-focused container
- `.container-narrow` - Narrow container for text content

### Grids
- `.grid-features` - 3-column feature grid (responsive)
- `.grid-testimonials` - 2-column testimonial grid
- `.grid-split` - Split layout (50/50)

### Typography Components
- `.heading-section` - Section heading styling
- `.heading-feature` - Feature heading styling
- `.text-muted` - Muted text color
- `.text-emphasis` - Emphasized text (primary color)

### Trust Elements
- `.trust-badge` - Trust indicator badge
- `.security-icon` - Security-themed icon styling

## Animation Classes

### Scroll Animations
- `.animate-on-scroll` - Base scroll animation class
- `.animate-on-scroll.in-view` - Visible state
- `.scroll-fade-in` - Fade in from bottom
- `.scroll-fade-in-left` - Fade in from left
- `.scroll-fade-in-right` - Fade in from right

### Hover Effects
- `.hover-lift` - Lift effect on hover
- `.hover-scale` - Scale effect on hover
- `.hover-glow` - Glow effect on hover

### Built-in Animations
- `animate-fade-in` - Simple fade in
- `animate-fade-in-up` - Fade in with upward motion
- `animate-bounce-subtle` - Subtle bounce animation

## Background Utilities

### Gradients
- `.hero-gradient` - Hero section gradient
- `.bg-automotive-gradient` - Automotive-themed gradient
- `.bg-dark-gradient` - Dark section gradient
- `.bg-trust-gradient` - Trust section gradient

### Text Gradients
- `.text-gradient-primary` - Primary color text gradient
- `.text-gradient-secondary` - Secondary color text gradient

## Usage Examples

### Hero Section
```html
<section class="hero-gradient section-large">
  <div class="container-landing">
    <h1 class="hero-title">Your Compelling Headline</h1>
    <p class="hero-subtitle">Supporting description text</p>
    <button class="btn-primary">Get Started</button>
  </div>
</section>
```

### Feature Card
```html
<div class="card-feature hover-lift">
  <div class="icon-feature"><!-- Icon --></div>
  <h3 class="heading-feature">Feature Title</h3>
  <p class="text-body text-muted">Feature description</p>
</div>
```

### Trust Section
```html
<section class="section-trust section">
  <div class="container-content">
    <h2 class="heading-section">Your Data Stays Yours</h2>
    <div class="trust-badge">
      <span class="security-icon">🔒</span>
      Local-first Storage
    </div>
  </div>
</section>
```

## Responsive Design

### Breakpoints
- `xs`: 360px+ (extra small phones)
- `sm`: 640px+ (small tablets)
- `md`: 768px+ (tablets)
- `lg`: 1024px+ (laptops)
- `xl`: 1280px+ (desktops)
- `2xl`: 1536px+ (large desktops)

### Mobile-First Utilities
- `.mobile-stack` - Stack on mobile, row on desktop
- `.mobile-center` - Center on mobile, left-align on desktop

## Accessibility Features

### Focus Management
- All interactive elements have proper focus indicators
- Skip links for keyboard navigation
- Screen reader utilities (`.sr-only`)

### Motion Preferences
- Respects `prefers-reduced-motion`
- Animations can be disabled system-wide

### Color Contrast
- All color combinations meet WCAG AA standards
- High contrast mode support included

## Performance Considerations

- System font stack for fast loading
- Optimized animations with `will-change` properties
- Lazy loading utilities for images
- Minimal CSS bundle size through utility-first approach