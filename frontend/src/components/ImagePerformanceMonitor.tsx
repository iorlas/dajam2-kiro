/**
 * Development-only component for monitoring image performance
 */
import { useState, useEffect } from 'react';
import { useImagePerformance } from './ResponsiveImage';

interface ImagePerformanceMonitorProps {
  enabled?: boolean;
}

export default function ImagePerformanceMonitor({ enabled = import.meta.env.DEV }: ImagePerformanceMonitorProps) {
  const [isVisible, setIsVisible] = useState(false);
  const stats = useImagePerformance();

  useEffect(() => {
    const handleKeyPress = (event: KeyboardEvent) => {
      // Toggle with Ctrl+Shift+I
      if (event.ctrlKey && event.shiftKey && event.key === 'I') {
        setIsVisible(prev => !prev);
      }
    };

    if (enabled) {
      window.addEventListener('keydown', handleKeyPress);
    }

    return () => {
      window.removeEventListener('keydown', handleKeyPress);
    };
  }, [enabled]);

  if (!enabled || !isVisible) {
    return null;
  }

  return (
    <div className="fixed bottom-4 right-4 bg-black/90 text-white p-4 rounded-lg shadow-lg z-50 max-w-sm">
      <div className="flex items-center justify-between mb-2">
        <h3 className="text-sm font-semibold">Image Performance</h3>
        <button
          onClick={() => setIsVisible(false)}
          className="text-gray-400 hover:text-white"
        >
          ×
        </button>
      </div>
      
      <div className="space-y-2 text-xs">
        <div className="flex justify-between">
          <span>Total Images:</span>
          <span>{stats.totalImages}</span>
        </div>
        
        <div className="flex justify-between">
          <span>Avg Load Time:</span>
          <span className={stats.averageLoadTime > 1000 ? 'text-red-400' : 'text-green-400'}>
            {stats.averageLoadTime.toFixed(0)}ms
          </span>
        </div>
        
        {stats.slowImages.length > 0 && (
          <div>
            <div className="text-red-400 font-medium">Slow Images:</div>
            <div className="max-h-20 overflow-y-auto">
              {stats.slowImages.map((src, index) => (
                <div key={index} className="text-red-300 truncate">
                  {src.split('/').pop()}
                </div>
              ))}
            </div>
          </div>
        )}
        
        <div className="pt-2 border-t border-gray-600 text-gray-400">
          Press Ctrl+Shift+I to toggle
        </div>
      </div>
    </div>
  );
}

// Hook for Core Web Vitals monitoring
export function useCoreWebVitals() {
  const [vitals, setVitals] = useState({
    lcp: 0, // Largest Contentful Paint
    fid: 0, // First Input Delay
    cls: 0, // Cumulative Layout Shift
  });

  useEffect(() => {
    // Only run in browsers that support the API
    if (typeof window === 'undefined' || !('PerformanceObserver' in window)) {
      return;
    }

    // LCP Observer
    const lcpObserver = new PerformanceObserver((list) => {
      const entries = list.getEntries();
      const lastEntry = entries[entries.length - 1] as any;
      setVitals(prev => ({ ...prev, lcp: lastEntry.startTime }));
    });

    // CLS Observer
    const clsObserver = new PerformanceObserver((list) => {
      let clsValue = 0;
      for (const entry of list.getEntries() as any[]) {
        if (!entry.hadRecentInput) {
          clsValue += entry.value;
        }
      }
      setVitals(prev => ({ ...prev, cls: clsValue }));
    });

    // FID Observer
    const fidObserver = new PerformanceObserver((list) => {
      for (const entry of list.getEntries() as any[]) {
        setVitals(prev => ({ ...prev, fid: entry.processingStart - entry.startTime }));
      }
    });

    try {
      lcpObserver.observe({ entryTypes: ['largest-contentful-paint'] });
      clsObserver.observe({ entryTypes: ['layout-shift'] });
      fidObserver.observe({ entryTypes: ['first-input'] });
    } catch (error) {
      console.warn('Performance monitoring not supported:', error);
    }

    return () => {
      lcpObserver.disconnect();
      clsObserver.disconnect();
      fidObserver.disconnect();
    };
  }, []);

  return vitals;
}

// Component for displaying Core Web Vitals
export function CoreWebVitalsMonitor({ enabled = import.meta.env.DEV }: { enabled?: boolean }) {
  const [isVisible, setIsVisible] = useState(false);
  const vitals = useCoreWebVitals();

  useEffect(() => {
    const handleKeyPress = (event: KeyboardEvent) => {
      // Toggle with Ctrl+Shift+V
      if (event.ctrlKey && event.shiftKey && event.key === 'V') {
        setIsVisible(prev => !prev);
      }
    };

    if (enabled) {
      window.addEventListener('keydown', handleKeyPress);
    }

    return () => {
      window.removeEventListener('keydown', handleKeyPress);
    };
  }, [enabled]);

  if (!enabled || !isVisible) {
    return null;
  }

  const getLCPColor = (lcp: number) => {
    if (lcp <= 2500) return 'text-green-400';
    if (lcp <= 4000) return 'text-yellow-400';
    return 'text-red-400';
  };

  const getFIDColor = (fid: number) => {
    if (fid <= 100) return 'text-green-400';
    if (fid <= 300) return 'text-yellow-400';
    return 'text-red-400';
  };

  const getCLSColor = (cls: number) => {
    if (cls <= 0.1) return 'text-green-400';
    if (cls <= 0.25) return 'text-yellow-400';
    return 'text-red-400';
  };

  return (
    <div className="fixed bottom-4 left-4 bg-black/90 text-white p-4 rounded-lg shadow-lg z-50 max-w-sm">
      <div className="flex items-center justify-between mb-2">
        <h3 className="text-sm font-semibold">Core Web Vitals</h3>
        <button
          onClick={() => setIsVisible(false)}
          className="text-gray-400 hover:text-white"
        >
          ×
        </button>
      </div>
      
      <div className="space-y-2 text-xs">
        <div className="flex justify-between">
          <span>LCP:</span>
          <span className={getLCPColor(vitals.lcp)}>
            {vitals.lcp.toFixed(0)}ms
          </span>
        </div>
        
        <div className="flex justify-between">
          <span>FID:</span>
          <span className={getFIDColor(vitals.fid)}>
            {vitals.fid.toFixed(0)}ms
          </span>
        </div>
        
        <div className="flex justify-between">
          <span>CLS:</span>
          <span className={getCLSColor(vitals.cls)}>
            {vitals.cls.toFixed(3)}
          </span>
        </div>
        
        <div className="pt-2 border-t border-gray-600 text-gray-400">
          Press Ctrl+Shift+V to toggle
        </div>
      </div>
    </div>
  );
}