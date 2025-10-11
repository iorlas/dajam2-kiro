/**
 * Final call-to-action section with conversion optimization
 * Provides a prominent, impossible-to-miss CTA with value reinforcement
 */
import { useScrollAnimation } from '../hooks/useScrollAnimation';

interface FinalCTASectionProps {
  onGetStarted: () => void;
}

export default function FinalCTASection({ onGetStarted }: FinalCTASectionProps) {
  const { elementRef: sectionRef, isVisible: sectionVisible } = useScrollAnimation({ threshold: 0.3 });

  return (
    <section className="bg-gradient-to-r from-blue-600 to-blue-700 py-12 sm:py-16 lg:py-20">
      <div 
        ref={sectionRef}
        className={`container mx-auto px-4 sm:px-6 lg:px-8 text-center animate-fade-in ${sectionVisible ? 'visible' : ''}`}
      >
        {/* Main Headline */}
        <h2 className="text-2xl xs:text-3xl sm:text-4xl lg:text-5xl font-bold text-white mb-4 sm:mb-6">
          Start Tracking Fuel Today
        </h2>
        
        {/* Supporting Message */}
        <p className="text-lg sm:text-xl lg:text-2xl text-blue-100 mb-3 sm:mb-4 max-w-3xl mx-auto leading-relaxed px-4">
          Join thousands of drivers who are already saving money and improving their fuel efficiency
        </p>
        
        {/* Value Proposition Summary */}
        <p className="text-base sm:text-lg text-blue-200 mb-6 sm:mb-8 max-w-2xl mx-auto px-4">
          Take control of your fuel costs with our local-first, privacy-focused tracking solution
        </p>

        {/* Value Reinforcement Points */}
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-6 mb-6 sm:mb-8 lg:mb-10 max-w-4xl mx-auto">
          <div className="group flex flex-col items-center">
            <div className="w-12 h-12 sm:w-16 sm:h-16 bg-green-500 rounded-full flex items-center justify-center mb-2 sm:mb-3 mx-auto group-hover:scale-110 group-hover:bg-green-400 transition-all duration-300">
              <svg className="w-6 h-6 sm:w-8 sm:h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1" />
              </svg>
            </div>
            <h3 className="text-base sm:text-lg font-semibold text-white mb-1 sm:mb-2">Save Money</h3>
            <p className="text-blue-100 text-xs sm:text-sm">Track expenses and optimize your fuel spending</p>
          </div>

          <div className="group flex flex-col items-center">
            <div className="w-12 h-12 sm:w-16 sm:h-16 bg-orange-500 rounded-full flex items-center justify-center mb-2 sm:mb-3 mx-auto group-hover:scale-110 group-hover:bg-orange-400 transition-all duration-300">
              <svg className="w-6 h-6 sm:w-8 sm:h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v4a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
              </svg>
            </div>
            <h3 className="text-base sm:text-lg font-semibold text-white mb-1 sm:mb-2">Improve Efficiency</h3>
            <p className="text-blue-100 text-xs sm:text-sm">Monitor performance and reduce fuel consumption</p>
          </div>

          <div className="group flex flex-col items-center">
            <div className="w-12 h-12 sm:w-16 sm:h-16 bg-purple-500 rounded-full flex items-center justify-center mb-2 sm:mb-3 mx-auto group-hover:scale-110 group-hover:bg-purple-400 transition-all duration-300">
              <svg className="w-6 h-6 sm:w-8 sm:h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h3 className="text-base sm:text-lg font-semibold text-white mb-1 sm:mb-2">Stay Private</h3>
            <p className="text-blue-100 text-xs sm:text-sm">Your data stays on your device, completely secure</p>
          </div>
        </div>

        {/* Primary CTA Button */}
        <button
          onClick={onGetStarted}
          className="group relative bg-orange-500 hover:bg-orange-600 text-white font-bold text-lg sm:text-xl px-8 py-3 sm:px-12 sm:py-4 rounded-lg shadow-lg transform hover:scale-110 hover:-translate-y-2 transition-all duration-300 mb-4 sm:mb-6 inline-flex items-center gap-2 sm:gap-3 min-h-[48px] touch-manipulation overflow-hidden"
          aria-label="Get started with fuel tracking"
        >
          {/* Shine effect */}
          <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -skew-x-12 -translate-x-full group-hover:translate-x-full transition-transform duration-700"></div>
          
          <span className="relative z-10">Get Started Free</span>
          <svg className="w-5 h-5 sm:w-6 sm:h-6 relative z-10 group-hover:translate-x-2 transition-transform duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
          </svg>
        </button>

        {/* Enhanced Trust Signals and Commitment Messaging */}
        <div className="bg-blue-800/30 rounded-lg p-4 sm:p-6 max-w-2xl mx-auto">
          <div className="text-blue-100 space-y-3">
            {/* Primary Commitment Message */}
            <p className="text-lg sm:text-xl font-semibold text-white">
              🎉 Free forever, no credit card required
            </p>
            
            {/* Privacy and Local-First Reassurance */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 text-xs sm:text-sm">
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5 text-green-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span>Your data stays on your device</span>
              </div>
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5 text-green-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span>No third-party data sharing</span>
              </div>
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5 text-green-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span>Works completely offline</span>
              </div>
              <div className="flex items-center gap-2">
                <svg className="w-5 h-5 text-green-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <span>No subscriptions or hidden fees</span>
              </div>
            </div>
            
            {/* Final Privacy Reassurance */}
            <div className="border-t border-blue-600 pt-3 mt-4">
              <p className="text-blue-200 text-sm leading-relaxed">
                <strong className="text-white">Privacy Promise:</strong> We believe your fuel data belongs to you. 
                That's why everything runs locally on your device with no cloud storage, no tracking, 
                and no data collection. Start tracking with complete peace of mind.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}