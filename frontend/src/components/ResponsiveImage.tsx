/**
 * Enhanced responsive image component with lazy loading and performance optimization
 */
import React, { useState, useRef, useEffect, useCallback } from 'react';
import { 
  ResponsiveImageConfig, 
  generateResponsiveSources, 
  generateWebPSources,
  LAZY_LOADING_OPTIONS,
  ImagePerformanceMonitor
} from '../utils/imageOptimization';

interface ResponsiveImageProps extends ResponsiveImageConfig {
  className?: string;
  onLoad?: () => void;
  onError?: () => void;
  placeholder?: React.ReactNode;
  fallback?: React.ReactNode;
}

export default function ResponsiveImage({
  src,
  alt,
  sizes = '(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw',
  priority = false,
  quality = 85, // eslint-disable-line @typescript-eslint/no-unused-vars -- kept for future optimization
  className = '',
  onLoad,
  onError,
  placeholder,
  fallback
}: ResponsiveImageProps) {
  const [isLoaded, setIsLoaded] = useState(false);
  const [isInView, setIsInView] = useState(priority);
  const [hasError, setHasError] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const imgRef = useRef<HTMLDivElement>(null);
  const performanceMonitor = ImagePerformanceMonitor.getInstance();

  // Intersection Observer for lazy loading
  useEffect(() => {
    if (priority || isInView) return;

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsInView(true);
          setIsLoading(true);
          performanceMonitor.startLoading(src);
          observer.disconnect();
        }
      },
      LAZY_LOADING_OPTIONS
    );

    if (imgRef.current) {
      observer.observe(imgRef.current);
    }

    return () => observer.disconnect();
  }, [priority, isInView, src, performanceMonitor]);

  const handleLoad = useCallback(() => {
    setIsLoaded(true);
    setIsLoading(false);
    performanceMonitor.finishLoading(src);
    onLoad?.();
  }, [src, onLoad, performanceMonitor]);

  const handleError = useCallback(() => {
    setHasError(true);
    setIsLoading(false);
    performanceMonitor.finishLoading(src);
    onError?.();
  }, [src, onError, performanceMonitor]);

  // Generate responsive sources
  const responsiveSources = generateResponsiveSources(src);
  const webpSources = generateWebPSources(src);

  // Default placeholder
  const defaultPlaceholder = (
    <div className="w-full h-full bg-gradient-to-br from-blue-100 to-gray-100 animate-pulse flex items-center justify-center">
      <div className="text-gray-400 text-xs sm:text-sm">
        {isLoading ? 'Loading...' : 'Image'}
      </div>
    </div>
  );

  // Default fallback for errors
  const defaultFallback = (
    <div className="w-full h-full bg-gradient-to-br from-gray-100 to-gray-200 flex items-center justify-center">
      <div className="text-center text-gray-500">
        <svg className="w-8 h-8 mx-auto mb-2 opacity-50" fill="currentColor" viewBox="0 0 20 20">
          <path fillRule="evenodd" d="M4 3a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V5a2 2 0 00-2-2H4zm12 12H4l4-8 3 6 2-4 3 6z" clipRule="evenodd" />
        </svg>
        <div className="text-xs">Image unavailable</div>
      </div>
    </div>
  );

  return (
    <div ref={imgRef} className={`relative overflow-hidden ${className}`}>
      {/* Show error fallback */}
      {hasError && (fallback || defaultFallback)}
      
      {/* Show loading placeholder or image */}
      {!hasError && (
        <>
          {/* Loading placeholder */}
          {(!isInView || !isLoaded) && (placeholder || defaultPlaceholder)}
          
          {/* Actual image */}
          {isInView && (
            <picture className={`block w-full h-full ${isLoaded ? 'opacity-100' : 'opacity-0'} transition-opacity duration-300`}>
              {/* WebP sources for modern browsers */}
              {webpSources.length > 0 && (
                <>
                  <source 
                    media="(max-width: 640px)" 
                    srcSet={webpSources[0]}
                    type="image/webp"
                  />
                  <source 
                    media="(max-width: 1024px)" 
                    srcSet={webpSources[1] || webpSources[0]}
                    type="image/webp"
                  />
                  <source 
                    srcSet={webpSources[2] || webpSources[1] || webpSources[0]}
                    type="image/webp"
                  />
                </>
              )}
              
              {/* Fallback sources */}
              {responsiveSources.length > 1 && (
                <>
                  <source 
                    media="(max-width: 640px)" 
                    srcSet={responsiveSources[0]}
                  />
                  <source 
                    media="(max-width: 1024px)" 
                    srcSet={responsiveSources[1] || responsiveSources[0]}
                  />
                </>
              )}
              
              <img
                src={src}
                alt={alt}
                onLoad={handleLoad}
                onError={handleError}
                loading={priority ? 'eager' : 'lazy'}
                decoding="async"
                sizes={sizes}
                className="w-full h-full object-cover"
                style={{
                  imageRendering: src.endsWith('.svg') ? 'crisp-edges' : 'auto'
                }}
              />
            </picture>
          )}
        </>
      )}
      
      {/* Loading indicator overlay */}
      {isLoading && isInView && !isLoaded && !hasError && (
        <div className="absolute inset-0 flex items-center justify-center bg-white/80 backdrop-blur-sm">
          <div className="flex items-center space-x-2 text-gray-600">
            <svg className="animate-spin w-4 h-4" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            <span className="text-xs">Loading...</span>
          </div>
        </div>
      )}
    </div>
  );
}

// Hook for preloading critical images
export function useImagePreloader(images: string[], priority: boolean = false) {
  useEffect(() => {
    if (typeof window === 'undefined') return;

    images.forEach(src => {
      const link = document.createElement('link');
      link.rel = priority ? 'preload' : 'prefetch';
      link.as = 'image';
      link.href = src;
      document.head.appendChild(link);
    });

    // Cleanup
    return () => {
      images.forEach(src => {
        const existingLink = document.querySelector(`link[href="${src}"]`);
        if (existingLink) {
          document.head.removeChild(existingLink);
        }
      });
    };
  }, [images, priority]);
}

// Hook for monitoring image performance
export function useImagePerformance() {
  const [stats, setStats] = useState({
    totalImages: 0,
    averageLoadTime: 0,
    slowImages: [] as string[]
  });

  useEffect(() => {
    const monitor = ImagePerformanceMonitor.getInstance();
    
    const updateStats = () => {
      setStats(monitor.getStats());
    };

    // Update stats every 5 seconds
    const interval = setInterval(updateStats, 5000);
    
    return () => clearInterval(interval);
  }, []);

  return stats;
}