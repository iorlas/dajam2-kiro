/**
 * Animation utilities for the landing page redesign
 * Provides scroll-based animations and interaction effects
 */

// Intersection Observer for scroll animations
export class ScrollAnimationObserver {
  private observer: IntersectionObserver;
  private elements: Set<Element> = new Set();

  constructor(options: IntersectionObserverInit = {}) {
    const defaultOptions: IntersectionObserverInit = {
      threshold: 0.1,
      rootMargin: '0px 0px -50px 0px',
      ...options,
    };

    this.observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible', 'in-view');
          // Remove from observation after animation to improve performance
          this.observer.unobserve(entry.target);
          this.elements.delete(entry.target);
        }
      });
    }, defaultOptions);
  }

  /**
   * Observe an element for scroll animations
   */
  observe(element: Element): void {
    if (!this.elements.has(element)) {
      this.elements.add(element);
      this.observer.observe(element);
    }
  }

  /**
   * Stop observing an element
   */
  unobserve(element: Element): void {
    this.observer.unobserve(element);
    this.elements.delete(element);
  }

  /**
   * Disconnect the observer and clean up
   */
  disconnect(): void {
    this.observer.disconnect();
    this.elements.clear();
  }
}

// Initialize scroll animations for elements with specific classes
export function initializeScrollAnimations(): ScrollAnimationObserver {
  const observer = new ScrollAnimationObserver();

  // Find all elements that should animate on scroll
  const animatedElements = document.querySelectorAll(
    '.animate-on-scroll, .scroll-fade-in, .scroll-fade-in-left, .scroll-fade-in-right'
  );

  animatedElements.forEach((element) => {
    observer.observe(element);
  });

  return observer;
}

// Staggered animation for multiple elements
export function staggerAnimation(
  elements: NodeListOf<Element> | Element[],
  delay: number = 100
): void {
  Array.from(elements).forEach((element, index) => {
    setTimeout(() => {
      element.classList.add('visible', 'in-view');
    }, index * delay);
  });
}

// Smooth scroll to element with offset
export function smoothScrollTo(
  target: string | Element,
  offset: number = 0
): void {
  const element = typeof target === 'string' 
    ? document.querySelector(target) 
    : target;

  if (!element) return;

  const elementPosition = element.getBoundingClientRect().top;
  const offsetPosition = elementPosition + window.pageYOffset - offset;

  window.scrollTo({
    top: offsetPosition,
    behavior: 'smooth'
  });
}

// Parallax effect for background elements
export function initializeParallax(): void {
  const parallaxElements = document.querySelectorAll('[data-parallax]');
  
  if (parallaxElements.length === 0) return;

  const handleScroll = () => {
    const scrolled = window.pageYOffset;
    
    parallaxElements.forEach((element) => {
      const rate = scrolled * -0.5;
      (element as HTMLElement).style.transform = `translateY(${rate}px)`;
    });
  };

  // Throttle scroll events for performance
  let ticking = false;
  const throttledScroll = () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        handleScroll();
        ticking = false;
      });
      ticking = true;
    }
  };

  window.addEventListener('scroll', throttledScroll, { passive: true });
}

// Hover effect utilities
export function addHoverEffects(): void {
  // Add hover effects to cards and buttons
  const hoverElements = document.querySelectorAll(
    '.card-hover, .hover-lift, .hover-scale, .hover-glow'
  );

  hoverElements.forEach((element) => {
    element.addEventListener('mouseenter', () => {
      element.classList.add('will-change-transform');
    });

    element.addEventListener('mouseleave', () => {
      element.classList.remove('will-change-transform');
    });
  });
}

// Typing animation for hero text
export function typewriterEffect(
  element: HTMLElement,
  text: string,
  speed: number = 50
): Promise<void> {
  return new Promise((resolve) => {
    element.textContent = '';
    let i = 0;

    const typeChar = () => {
      if (i < text.length) {
        element.textContent += text.charAt(i);
        i++;
        setTimeout(typeChar, speed);
      } else {
        resolve();
      }
    };

    typeChar();
  });
}

// Counter animation for statistics
export function animateCounter(
  element: HTMLElement,
  start: number,
  end: number,
  duration: number = 2000,
  suffix: string = ''
): void {
  const startTime = performance.now();
  
  const updateCounter = (currentTime: number) => {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    
    // Easing function for smooth animation
    const easeOutQuart = 1 - Math.pow(1 - progress, 4);
    const current = Math.floor(start + (end - start) * easeOutQuart);
    
    element.textContent = current.toLocaleString() + suffix;
    
    if (progress < 1) {
      requestAnimationFrame(updateCounter);
    }
  };
  
  requestAnimationFrame(updateCounter);
}

// Initialize all animations when DOM is ready
export function initializeLandingPageAnimations(): () => void {
  let scrollObserver: ScrollAnimationObserver | null = null;

  const init = () => {
    // Check if user prefers reduced motion
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    
    if (!prefersReducedMotion) {
      scrollObserver = initializeScrollAnimations();
      initializeParallax();
      addHoverEffects();
    }
  };

  // Initialize when DOM is ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  // Return cleanup function
  return () => {
    if (scrollObserver) {
      scrollObserver.disconnect();
    }
  };
}

// Utility to check if animations should be enabled
export function shouldEnableAnimations(): boolean {
  return !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
}

// Performance-optimized debounce function
export function debounce<T extends (...args: any[]) => any>(
  func: T,
  wait: number
): (...args: Parameters<T>) => void {
  let timeout: number;
  
  return (...args: Parameters<T>) => {
    clearTimeout(timeout);
    timeout = window.setTimeout(() => func(...args), wait);
  };
}

// Throttle function for scroll events
export function throttle<T extends (...args: any[]) => any>(
  func: T,
  limit: number
): (...args: Parameters<T>) => void {
  let inThrottle: boolean;
  
  return (...args: Parameters<T>) => {
    if (!inThrottle) {
      func(...args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
}