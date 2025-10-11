/**
 * Image optimization utilities for responsive design and performance
 */

export interface ResponsiveImageConfig {
  src: string;
  alt: string;
  sizes?: string;
  priority?: boolean;
  quality?: number;
}

export interface ImageBreakpoint {
  width: number;
  suffix: string;
}

// Standard responsive breakpoints for images
export const IMAGE_BREAKPOINTS: ImageBreakpoint[] = [
  { width: 640, suffix: 'sm' },   // Mobile
  { width: 1024, suffix: 'md' },  // Tablet
  { width: 1920, suffix: 'lg' },  // Desktop
];

/**
 * Generate responsive image sources for different screen sizes
 */
export function generateResponsiveSources(src: string, breakpoints: ImageBreakpoint[] = IMAGE_BREAKPOINTS): string[] {
  if (src.endsWith('.svg')) {
    return [src]; // SVGs are scalable, no need for multiple sizes
  }

  const extension = src.split('.').pop();
  const baseName = src.replace(`.${extension}`, '');
  
  return breakpoints.map(bp => `${baseName}-${bp.suffix}.${extension}`);
}

/**
 * Generate WebP sources for modern browsers
 */
export function generateWebPSources(src: string, breakpoints: ImageBreakpoint[] = IMAGE_BREAKPOINTS): string[] {
  if (src.endsWith('.svg')) {
    return []; // SVGs don't need WebP conversion
  }

  const baseName = src.replace(/\.[^.]+$/, '');
  
  return breakpoints.map(bp => `${baseName}-${bp.suffix}.webp`);
}

/**
 * Get the appropriate image size based on viewport width
 */
export function getOptimalImageSize(viewportWidth: number, breakpoints: ImageBreakpoint[] = IMAGE_BREAKPOINTS): string {
  for (const breakpoint of breakpoints) {
    if (viewportWidth <= breakpoint.width) {
      return breakpoint.suffix;
    }
  }
  return breakpoints[breakpoints.length - 1].suffix;
}

/**
 * Generate sizes attribute for responsive images
 */
export function generateSizesAttribute(
  mobileSize = '100vw',
  tabletSize = '50vw', 
  desktopSize = '33vw'
): string {
  return `(max-width: 640px) ${mobileSize}, (max-width: 1024px) ${tabletSize}, ${desktopSize}`;
}

/**
 * Preload critical images for better performance
 */
export function preloadImage(src: string, priority: boolean = false): void {
  if (typeof window === 'undefined') return;

  const link = document.createElement('link');
  link.rel = priority ? 'preload' : 'prefetch';
  link.as = 'image';
  link.href = src;
  
  // Add to head
  document.head.appendChild(link);
}

/**
 * Check if WebP is supported by the browser
 */
export function supportsWebP(): Promise<boolean> {
  return new Promise((resolve) => {
    const webP = new Image();
    webP.onload = webP.onerror = () => {
      resolve(webP.height === 2);
    };
    webP.src = 'data:image/webp;base64,UklGRjoAAABXRUJQVlA4IC4AAACyAgCdASoCAAIALmk0mk0iIiIiIgBoSygABc6WWgAA/veff/0PP8bA//LwYAAA';
  });
}

/**
 * Optimize SVG by removing unnecessary attributes and whitespace
 */
export function optimizeSVG(svgContent: string): string {
  return svgContent
    // Remove comments
    .replace(/<!--[\s\S]*?-->/g, '')
    // Remove unnecessary whitespace
    .replace(/\s+/g, ' ')
    // Remove empty attributes
    .replace(/\s*=\s*['"]\s*['"]/g, '')
    // Trim
    .trim();
}

/**
 * Create a responsive image component configuration
 */
export function createResponsiveImageConfig(
  src: string,
  alt: string,
  options: Partial<ResponsiveImageConfig> = {}
): ResponsiveImageConfig {
  return {
    src,
    alt,
    sizes: options.sizes || generateSizesAttribute(),
    priority: options.priority || false,
    quality: options.quality || 85,
    ...options
  };
}

/**
 * Calculate the optimal image dimensions for a given container
 */
export function calculateOptimalDimensions(
  containerWidth: number,
  containerHeight: number,
  devicePixelRatio: number = window.devicePixelRatio || 1
): { width: number; height: number } {
  return {
    width: Math.ceil(containerWidth * devicePixelRatio),
    height: Math.ceil(containerHeight * devicePixelRatio)
  };
}

/**
 * Lazy loading intersection observer options
 */
export const LAZY_LOADING_OPTIONS: IntersectionObserverInit = {
  threshold: 0.1,
  rootMargin: '50px', // Start loading 50px before the image comes into view
};

/**
 * Performance monitoring for image loading
 */
export class ImagePerformanceMonitor {
  private static instance: ImagePerformanceMonitor;
  private loadTimes: Map<string, number> = new Map();
  private startTimes: Map<string, number> = new Map();

  static getInstance(): ImagePerformanceMonitor {
    if (!ImagePerformanceMonitor.instance) {
      ImagePerformanceMonitor.instance = new ImagePerformanceMonitor();
    }
    return ImagePerformanceMonitor.instance;
  }

  startLoading(src: string): void {
    this.startTimes.set(src, performance.now());
  }

  finishLoading(src: string): void {
    const startTime = this.startTimes.get(src);
    if (startTime) {
      const loadTime = performance.now() - startTime;
      this.loadTimes.set(src, loadTime);
      this.startTimes.delete(src);
      
      // Log slow loading images in development
      if (import.meta.env.DEV && loadTime > 1000) {
        console.warn(`Slow image loading detected: ${src} took ${loadTime.toFixed(2)}ms`);
      }
    }
  }

  getAverageLoadTime(): number {
    const times = Array.from(this.loadTimes.values());
    return times.length > 0 ? times.reduce((a, b) => a + b, 0) / times.length : 0;
  }

  getStats(): { totalImages: number; averageLoadTime: number; slowImages: string[] } {
    const slowImages = Array.from(this.loadTimes.entries())
      .filter(([, time]) => time > 1000)
      .map(([src]) => src);

    return {
      totalImages: this.loadTimes.size,
      averageLoadTime: this.getAverageLoadTime(),
      slowImages
    };
  }
}