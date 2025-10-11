/**
 * Enhanced hero section component with compelling value proposition messaging
 */
import { useScrollAnimation, useParallaxScroll } from '../hooks/useScrollAnimation';

interface HeroSectionProps {
  onGetStarted: () => void;
}

export default function HeroSection({ onGetStarted }: HeroSectionProps) {
  const { elementRef: contentRef, isVisible: contentVisible } = useScrollAnimation({ threshold: 0.1 });
  const { elementRef: visualRef, isVisible: visualVisible } = useScrollAnimation({ threshold: 0.2, delay: 200 });
  const { elementRef: backgroundRef, offset } = useParallaxScroll(0.3);

  return (
    <section className="relative overflow-hidden bg-gradient-to-br from-blue-50 via-indigo-50 to-orange-50">
      {/* Automotive Background Pattern */}
      <div 
        ref={backgroundRef}
        className="absolute inset-0 opacity-5 parallax-element"
        style={{ transform: `translateY(${offset * 0.5}px)` }}
      >
        <svg className="w-full h-full" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <pattern id="automotive-pattern" x="0" y="0" width="20" height="20" patternUnits="userSpaceOnUse">
              {/* Fuel pump icon pattern */}
              <path d="M8 2C8 1.44772 8.44772 1 9 1H11C11.5523 1 12 1.44772 12 2V3H13C13.5523 3 14 3.44772 14 4V6C14 6.55228 13.5523 7 13 7H12V14C12 14.5523 11.5523 15 11 15H9C8.44772 15 8 14.5523 8 14V2Z" fill="currentColor"/>
              <circle cx="6" cy="10" r="1" fill="currentColor"/>
              <circle cx="14" cy="6" r="1" fill="currentColor"/>
            </pattern>
          </defs>
          <rect width="100" height="100" fill="url(#automotive-pattern)" className="text-blue-600"/>
        </svg>
      </div>

      {/* Gradient Overlay */}
      <div className="absolute inset-0 bg-gradient-to-r from-blue-600/5 via-transparent to-orange-500/5"></div>
      
      {/* Floating Automotive Icons */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        {/* Fuel pump icon - top left */}
        <div className="absolute top-20 left-10 text-blue-200 opacity-20 animate-pulse">
          <svg className="w-16 h-16" fill="currentColor" viewBox="0 0 24 24">
            <path d="M14,2H10A2,2 0 0,0 8,4V7H6A1,1 0 0,0 5,8V10A1,1 0 0,0 6,11H8V20A2,2 0 0,0 10,22H14A2,2 0 0,0 16,20V11H18A1,1 0 0,0 19,10V8A1,1 0 0,0 18,7H16V4A2,2 0 0,0 14,2M14,4V7H10V4H14Z"/>
          </svg>
        </div>
        
        {/* Car icon - top right */}
        <div className="absolute top-32 right-20 text-orange-200 opacity-20 animate-pulse" style={{animationDelay: '1s'}}>
          <svg className="w-20 h-20" fill="currentColor" viewBox="0 0 24 24">
            <path d="M5,11L6.5,6.5H17.5L19,11M17.5,16A1.5,1.5 0 0,1 16,14.5A1.5,1.5 0 0,1 17.5,13A1.5,1.5 0 0,1 19,14.5A1.5,1.5 0 0,1 17.5,16M6.5,16A1.5,1.5 0 0,1 5,14.5A1.5,1.5 0 0,1 6.5,13A1.5,1.5 0 0,1 8,14.5A1.5,1.5 0 0,1 6.5,16M18.92,6C18.72,5.42 18.16,5 17.5,5H6.5C5.84,5 5.28,5.42 5.08,6L3,12V20A1,1 0 0,0 4,21H5A1,1 0 0,0 6,20V19H18V20A1,1 0 0,0 19,21H20A1,1 0 0,0 21,20V12L18.92,6Z"/>
          </svg>
        </div>
        
        {/* Speedometer icon - bottom left */}
        <div className="absolute bottom-20 left-20 text-blue-200 opacity-20 animate-pulse" style={{animationDelay: '2s'}}>
          <svg className="w-14 h-14" fill="currentColor" viewBox="0 0 24 24">
            <path d="M12,16A3,3 0 0,1 9,13C9,11.88 9.61,10.9 10.5,10.39L20.21,4.77L14.68,14.35C14.18,15.33 13.17,16 12,16M12,3C13.81,3 15.5,3.5 16.97,4.32L14.87,5.53C14,5.19 13,5 12,5A8,8 0 0,0 4,13C4,15.21 4.89,17.21 6.34,18.65H6.35C6.74,19.04 6.74,19.67 6.35,20.06C5.96,20.45 5.33,20.45 4.94,20.06C3.1,18.22 2,15.76 2,13A10,10 0 0,1 12,3M22,13C22,15.76 20.9,18.22 19.06,20.06C18.67,20.45 18.04,20.45 17.65,20.06C17.26,19.67 17.26,19.04 17.65,18.65C19.11,17.21 20,15.21 20,13C20,12 19.81,11 19.47,10.13L20.68,8.03C21.5,9.5 22,11.19 22,13Z"/>
          </svg>
        </div>
        
        {/* Gas station icon - bottom right */}
        <div className="absolute bottom-32 right-10 text-orange-200 opacity-20 animate-pulse" style={{animationDelay: '3s'}}>
          <svg className="w-12 h-12" fill="currentColor" viewBox="0 0 24 24">
            <path d="M3,4A2,2 0 0,1 5,2H11A2,2 0 0,1 13,4V12A2,2 0 0,1 11,14H5A2,2 0 0,1 3,12V4M5,4V12H11V4H5M16,6V9H18.5A2.5,2.5 0 0,1 21,11.5V16.5A2.5,2.5 0 0,1 18.5,19A2.5,2.5 0 0,1 16,16.5V15H15V22H13V4A2,2 0 0,1 15,2H16V6Z"/>
          </svg>
        </div>
      </div>

      {/* Hero Content */}
      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 sm:py-16 lg:py-20 xl:py-24">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 sm:gap-10 lg:gap-12 xl:gap-16 items-center">
          {/* Content Column */}
          <div 
            ref={contentRef}
            className={`text-center lg:text-left animate-fade-in-left ${contentVisible ? 'visible' : ''}`}
          >
            {/* Trust Indicators */}
            <div className="flex flex-wrap justify-center lg:justify-start gap-2 sm:gap-3 mb-6">
              <span className="inline-flex items-center px-3 py-1.5 sm:px-4 sm:py-2 rounded-full text-xs sm:text-sm font-semibold bg-gradient-to-r from-green-100 to-green-200 text-green-800 border border-green-300 shadow-sm hover:shadow-md transition-shadow duration-200">
                <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M12,1L3,5V11C3,16.55 6.84,21.74 12,23C17.16,21.74 21,16.55 21,11V5L12,1M10,17L6,13L7.41,11.59L10,14.17L16.59,7.58L18,9L10,17Z"/>
                </svg>
                Local-first
              </span>
              <span className="inline-flex items-center px-3 py-1.5 sm:px-4 sm:py-2 rounded-full text-xs sm:text-sm font-semibold bg-gradient-to-r from-blue-100 to-blue-200 text-blue-800 border border-blue-300 shadow-sm hover:shadow-md transition-shadow duration-200">
                <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M12,17A2,2 0 0,0 14,15C14,13.89 13.1,13 12,13A2,2 0 0,0 10,15A2,2 0 0,0 12,17M18,8A2,2 0 0,1 20,10V20A2,2 0 0,1 18,22H6A2,2 0 0,1 4,20V10C4,8.89 4.9,8 6,8H7V6A5,5 0 0,1 12,1A5,5 0 0,1 17,6V8H18M12,3A3,3 0 0,0 9,6V8H15V6A3,3 0 0,0 12,3Z"/>
                </svg>
                Privacy-focused
              </span>
              <span className="inline-flex items-center px-3 py-1.5 sm:px-4 sm:py-2 rounded-full text-xs sm:text-sm font-semibold bg-gradient-to-r from-orange-100 to-orange-200 text-orange-800 border border-orange-300 shadow-sm hover:shadow-md transition-shadow duration-200">
                <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M7,10L12,15L17,10H7Z"/>
                </svg>
                Free forever
              </span>
            </div>

            {/* Main Headline */}
            <h1 className="text-3xl xs:text-4xl sm:text-5xl lg:text-6xl xl:text-7xl font-bold text-gray-900 leading-tight mb-4 sm:mb-6">
              Stop guessing your
              <span className="block text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-orange-500">
                fuel costs
              </span>
            </h1>

            {/* Supporting Subheadline */}
            <p className="text-base sm:text-lg lg:text-xl xl:text-2xl text-gray-600 leading-relaxed mb-6 sm:mb-8 max-w-2xl mx-auto lg:mx-0">
              Track every fill-up, discover your real fuel efficiency, and 
              <strong className="text-gray-900"> save money on every drive</strong>. 
              Your data stays private and secure on your device.
            </p>

            {/* Value Proposition Points */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 mb-6 sm:mb-8 text-left">
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-6 h-6 bg-green-100 rounded-full flex items-center justify-center mt-0.5">
                  <svg className="w-4 h-4 text-green-600" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                </div>
                <div>
                  <p className="text-gray-900 font-medium">Save $200+ per year</p>
                  <p className="text-gray-600 text-sm">Average savings from better fuel habits</p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-6 h-6 bg-green-100 rounded-full flex items-center justify-center mt-0.5">
                  <svg className="w-4 h-4 text-green-600" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                </div>
                <div>
                  <p className="text-gray-900 font-medium">Know your real MPG</p>
                  <p className="text-gray-600 text-sm">Accurate tracking vs. dashboard estimates</p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-6 h-6 bg-green-100 rounded-full flex items-center justify-center mt-0.5">
                  <svg className="w-4 h-4 text-green-600" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                </div>
                <div>
                  <p className="text-gray-900 font-medium">Find cheapest stations</p>
                  <p className="text-gray-600 text-sm">Track prices and optimize routes</p>
                </div>
              </div>
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-6 h-6 bg-green-100 rounded-full flex items-center justify-center mt-0.5">
                  <svg className="w-4 h-4 text-green-600" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                    <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                  </svg>
                </div>
                <div>
                  <p className="text-gray-900 font-medium">100% private data</p>
                  <p className="text-gray-600 text-sm">No cloud, no tracking, no sharing</p>
                </div>
              </div>
            </div>

            {/* Call-to-Action Buttons */}
            <div className="flex flex-col sm:flex-row gap-3 sm:gap-4 justify-center lg:justify-start">
              <button
                onClick={onGetStarted}
                className="group relative inline-flex items-center justify-center px-6 py-3 sm:px-8 sm:py-4 lg:px-10 lg:py-5 text-base sm:text-lg font-bold text-white bg-gradient-to-r from-orange-500 via-orange-600 to-red-500 rounded-xl shadow-2xl hover:shadow-orange-500/25 focus:outline-none focus:ring-4 focus:ring-orange-500/50 focus:ring-offset-2 transform transition-all duration-300 hover:scale-105 sm:hover:scale-110 hover:-translate-y-1 active:scale-95 overflow-hidden min-h-[48px] touch-manipulation"
              >
                {/* Animated background */}
                <div className="absolute inset-0 bg-gradient-to-r from-orange-600 via-red-500 to-orange-700 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
                
                {/* Shine effect */}
                <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -skew-x-12 -translate-x-full group-hover:translate-x-full transition-transform duration-700"></div>
                
                {/* Fuel pump icon */}
                <svg className="mr-3 w-6 h-6 relative z-10 group-hover:animate-pulse" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M14,2H10A2,2 0 0,0 8,4V7H6A1,1 0 0,0 5,8V10A1,1 0 0,0 6,11H8V20A2,2 0 0,0 10,22H14A2,2 0 0,0 16,20V11H18A1,1 0 0,0 19,10V8A1,1 0 0,0 18,7H16V4A2,2 0 0,0 14,2M14,4V7H10V4H14Z"/>
                </svg>
                
                <span className="relative z-10 group-hover:text-white transition-colors duration-200">Start tracking fuel</span>
                
                <svg className="ml-3 w-6 h-6 relative z-10 group-hover:translate-x-2 transition-transform duration-300" fill="currentColor" viewBox="0 0 20 20" aria-hidden="true">
                  <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                </svg>
              </button>
              
              <button className="group inline-flex items-center justify-center px-6 py-3 sm:px-8 sm:py-4 lg:py-5 text-base sm:text-lg font-semibold text-gray-700 bg-white/80 backdrop-blur-sm border-2 border-gray-300 rounded-xl hover:bg-white hover:border-blue-400 hover:text-blue-700 focus:outline-none focus:ring-4 focus:ring-blue-500/50 focus:ring-offset-2 transition-all duration-300 hover:scale-105 hover:shadow-lg min-h-[48px] touch-manipulation">
                <svg className="mr-3 w-5 h-5 group-hover:scale-110 transition-transform duration-200" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M15,4A8,8 0 0,1 23,12A8,8 0 0,1 15,20A8,8 0 0,1 7,12A8,8 0 0,1 15,4M15,18A6,6 0 0,0 21,12A6,6 0 0,0 15,6A6,6 0 0,0 9,12A6,6 0 0,0 15,18M15,12L10.5,16L9,14.5L11.5,12L9,9.5L10.5,8L15,12Z"/>
                </svg>
                <span className="group-hover:text-blue-700 transition-colors duration-200">See how it works</span>
              </button>
            </div>
          </div>

          {/* Visual Column */}
          <div 
            ref={visualRef}
            className={`relative animate-fade-in-right ${visualVisible ? 'visible' : ''}`}
          >
            {/* Dashboard Preview Placeholder */}
            <div className="relative bg-white rounded-2xl shadow-2xl p-6 transform rotate-2 hover:rotate-0 transition-transform duration-300">
              <div className="bg-gradient-to-br from-blue-50 to-indigo-100 rounded-lg p-4 mb-4">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-lg font-semibold text-gray-900">Monthly Summary</h3>
                  <span className="text-2xl">⛽</span>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <p className="text-sm text-gray-600">Total Spent</p>
                    <p className="text-2xl font-bold text-gray-900">$127.50</p>
                    <p className="text-sm text-green-600">↓ $47 saved</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Avg Efficiency</p>
                    <p className="text-2xl font-bold text-gray-900">7.2L/100km</p>
                    <p className="text-sm text-green-600">↑ 15% better</p>
                  </div>
                </div>
              </div>
              
              <div className="space-y-3">
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div className="flex items-center space-x-3">
                    <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center">
                      <span className="text-sm">🚗</span>
                    </div>
                    <div>
                      <p className="font-medium text-gray-900">2019 Honda Civic</p>
                      <p className="text-sm text-gray-600">6.8 L/100km</p>
                    </div>
                  </div>
                  <p className="font-semibold text-gray-900">$89.20</p>
                </div>
                
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div className="flex items-center space-x-3">
                    <div className="w-8 h-8 bg-orange-100 rounded-full flex items-center justify-center">
                      <span className="text-sm">🚙</span>
                    </div>
                    <div>
                      <p className="font-medium text-gray-900">2021 Toyota RAV4</p>
                      <p className="text-sm text-gray-600">8.1 L/100km</p>
                    </div>
                  </div>
                  <p className="font-semibold text-gray-900">$38.30</p>
                </div>
              </div>
            </div>
            
            {/* Floating Stats */}
            <div className="absolute -top-4 -right-4 bg-white rounded-lg shadow-lg p-4 transform -rotate-6 hover:rotate-0 transition-transform duration-300">
              <div className="text-center">
                <p className="text-2xl font-bold text-green-600">$200+</p>
                <p className="text-sm text-gray-600">Yearly savings</p>
              </div>
            </div>
            
            <div className="absolute -bottom-4 -left-4 bg-white rounded-lg shadow-lg p-4 transform rotate-6 hover:rotate-0 transition-transform duration-300">
              <div className="text-center">
                <p className="text-2xl font-bold text-blue-600">15%</p>
                <p className="text-sm text-gray-600">Better efficiency</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}