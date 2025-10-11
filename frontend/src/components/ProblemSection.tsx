/**
 * Problem statement section highlighting driver frustrations with fuel tracking
 */
import { useScrollAnimation, useStaggeredAnimation } from '../hooks/useScrollAnimation';

interface PainPoint {
  icon: string;
  title: string;
  description: string;
}

export default function ProblemSection() {
  const { elementRef: headerRef, isVisible: headerVisible } = useScrollAnimation({ threshold: 0.2 });
  const { containerRef: painPointsRef, visibleItems } = useStaggeredAnimation(3, 150);
  const { elementRef: transitionRef, isVisible: transitionVisible } = useScrollAnimation({ threshold: 0.3, delay: 300 });

  const painPoints: PainPoint[] = [
    {
      icon: "🤔",
      title: "Guessing fuel costs",
      description: "You never know if you're spending too much on fuel or which stations offer the best value for your money."
    },
    {
      icon: "📊",
      title: "No real efficiency data",
      description: "Your car's dashboard MPG is often inaccurate, leaving you clueless about your actual fuel consumption patterns."
    },
    {
      icon: "💸",
      title: "Hidden money drains",
      description: "Small inefficiencies and poor driving habits silently cost you hundreds of dollars per year without you realizing it."
    }
  ];

  return (
    <section className="relative bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 py-12 sm:py-16 lg:py-20 overflow-hidden">
      {/* Background Pattern */}
      <div className="absolute inset-0 opacity-10">
        <svg className="w-full h-full" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <pattern id="problem-pattern" x="0" y="0" width="20" height="20" patternUnits="userSpaceOnUse">
              <circle cx="10" cy="10" r="1" fill="currentColor"/>
              <circle cx="5" cy="5" r="0.5" fill="currentColor"/>
              <circle cx="15" cy="15" r="0.5" fill="currentColor"/>
            </pattern>
          </defs>
          <rect width="100" height="100" fill="url(#problem-pattern)" className="text-white"/>
        </svg>
      </div>

      {/* Floating Question Marks */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 text-red-400 opacity-30 animate-pulse">
          <svg className="w-12 h-12" fill="currentColor" viewBox="0 0 24 24">
            <path d="M11,18H13V16H11V18M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,20C7.59,20 4,16.41 4,12C4,7.59 7.59,4 12,4C16.41,4 20,7.59 20,12C20,16.41 16.41,20 12,20M12,6A4,4 0 0,0 8,10H10A2,2 0 0,1 12,8A2,2 0 0,1 14,10C14,12 11,11.75 11,15H13C13,12.75 16,12.5 16,10A4,4 0 0,0 12,6Z"/>
          </svg>
        </div>
        
        <div className="absolute top-32 right-20 text-orange-400 opacity-30 animate-pulse" style={{animationDelay: '1s'}}>
          <svg className="w-16 h-16" fill="currentColor" viewBox="0 0 24 24">
            <path d="M11,18H13V16H11V18M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,20C7.59,20 4,16.41 4,12C4,7.59 7.59,4 12,4C16.41,4 20,7.59 20,12C20,16.41 16.41,20 12,20M12,6A4,4 0 0,0 8,10H10A2,2 0 0,1 12,8A2,2 0 0,1 14,10C14,12 11,11.75 11,15H13C13,12.75 16,12.5 16,10A4,4 0 0,0 12,6Z"/>
          </svg>
        </div>
        
        <div className="absolute bottom-20 left-20 text-red-400 opacity-30 animate-pulse" style={{animationDelay: '2s'}}>
          <svg className="w-10 h-10" fill="currentColor" viewBox="0 0 24 24">
            <path d="M11,18H13V16H11V18M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,20C7.59,20 4,16.41 4,12C4,7.59 7.59,4 12,4C16.41,4 20,7.59 20,12C20,16.41 16.41,20 12,20M12,6A4,4 0 0,0 8,10H10A2,2 0 0,1 12,8A2,2 0 0,1 14,10C14,12 11,11.75 11,15H13C13,12.75 16,12.5 16,10A4,4 0 0,0 12,6Z"/>
          </svg>
        </div>
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div 
          ref={headerRef}
          className={`text-center mb-8 sm:mb-12 lg:mb-16 animate-fade-in ${headerVisible ? 'visible' : ''}`}
        >
          <h2 className="text-2xl xs:text-3xl sm:text-4xl lg:text-5xl font-bold text-white leading-tight mb-4 sm:mb-6">
            Tired of driving
            <span className="block text-transparent bg-clip-text bg-gradient-to-r from-red-400 to-orange-400">
              in the dark?
            </span>
          </h2>
          <p className="text-base sm:text-lg lg:text-xl text-gray-300 leading-relaxed max-w-3xl mx-auto px-4">
            Every day, drivers waste money and fuel because they don't have the right information. 
            Sound familiar?
          </p>
        </div>

        {/* Pain Points Grid */}
        <div 
          ref={painPointsRef}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8 lg:gap-12 mb-8 sm:mb-12"
        >
          {painPoints.map((painPoint, index) => (
            <div 
              key={index}
              className={`group relative bg-white/5 backdrop-blur-sm border border-white/10 rounded-2xl p-6 sm:p-8 text-center hover:bg-white/10 hover:border-white/20 transition-all duration-300 hover:scale-105 hover:-translate-y-2 animate-scale-in ${visibleItems.has(index) ? 'visible' : ''}`}
            >
              {/* Glow effect on hover */}
              <div className="absolute inset-0 bg-gradient-to-br from-red-500/20 to-orange-500/20 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300 blur-xl"></div>
              
              <div className="relative z-10">
                {/* Icon */}
                <div className="text-4xl sm:text-5xl lg:text-6xl mb-4 sm:mb-6 group-hover:scale-110 transition-transform duration-300">
                  {painPoint.icon}
                </div>
                
                {/* Title */}
                <h3 className="text-lg sm:text-xl lg:text-2xl font-bold text-white mb-3 sm:mb-4 group-hover:text-orange-300 transition-colors duration-300">
                  {painPoint.title}
                </h3>
                
                {/* Description */}
                <p className="text-sm sm:text-base text-gray-300 leading-relaxed group-hover:text-gray-200 transition-colors duration-300">
                  {painPoint.description}
                </p>
              </div>
            </div>
          ))}
        </div>

        {/* Transition Message */}
        <div 
          ref={transitionRef}
          className={`text-center animate-fade-in ${transitionVisible ? 'visible' : ''}`}
        >
          <div className="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-br from-orange-500 to-red-500 rounded-full mb-6 animate-pulse">
            <svg className="w-8 h-8 text-white" fill="currentColor" viewBox="0 0 24 24">
              <path d="M12,2A10,10 0 0,1 22,12A10,10 0 0,1 12,22A10,10 0 0,1 2,12A10,10 0 0,1 12,2M12,17L16,12H13V8H11V12H8L12,17Z"/>
            </svg>
          </div>
          <h3 className="text-2xl sm:text-3xl font-bold text-white mb-4">
            What if you could change all that?
          </h3>
          <p className="text-lg text-gray-300 max-w-2xl mx-auto leading-relaxed mb-8">
            Imagine having complete visibility into your fuel costs, efficiency, and savings opportunities. 
            <strong className="text-white"> It's time to take control.</strong>
          </p>
          
          {/* Solution Preview */}
          <div className="bg-gradient-to-r from-blue-600/20 to-orange-500/20 backdrop-blur-sm border border-white/20 rounded-2xl p-8 max-w-4xl mx-auto">
            <h4 className="text-xl font-semibold text-white mb-6">
              Meet your fuel tracking solution
            </h4>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-6 text-center">
              <div className="group">
                <div className="w-12 h-12 bg-green-500/20 rounded-full flex items-center justify-center mx-auto mb-3 group-hover:bg-green-500/30 transition-colors duration-300">
                  <svg className="w-6 h-6 text-green-400" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12,2A10,10 0 0,1 22,12A10,10 0 0,1 12,22A10,10 0 0,1 2,12A10,10 0 0,1 12,2M11,16.5L18,9.5L16.5,8L11,13.5L7.5,10L6,11.5L11,16.5Z"/>
                  </svg>
                </div>
                <p className="text-white font-medium">Track every fill-up</p>
                <p className="text-gray-300 text-sm">Know exactly where your money goes</p>
              </div>
              
              <div className="group">
                <div className="w-12 h-12 bg-blue-500/20 rounded-full flex items-center justify-center mx-auto mb-3 group-hover:bg-blue-500/30 transition-colors duration-300">
                  <svg className="w-6 h-6 text-blue-400" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M16,6L18.29,8.29L13.41,13.17L9.41,9.17L2,16.59L3.41,18L9.41,12L13.41,16L19.71,9.71L22,12V6H16Z"/>
                  </svg>
                </div>
                <p className="text-white font-medium">Discover real efficiency</p>
                <p className="text-gray-300 text-sm">Get accurate MPG and consumption data</p>
              </div>
              
              <div className="group">
                <div className="w-12 h-12 bg-orange-500/20 rounded-full flex items-center justify-center mx-auto mb-3 group-hover:bg-orange-500/30 transition-colors duration-300">
                  <svg className="w-6 h-6 text-orange-400" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M7,15H9C9,16.08 10.37,17 12,17C13.63,17 15,16.08 15,15C15,13.9 13.96,13.5 11.76,12.97C9.64,12.44 7,11.78 7,9C7,7.21 8.47,5.69 10.5,5.18V3H13.5V5.18C15.53,5.69 17,7.21 17,9H15C15,7.92 13.63,7 12,7C10.37,7 9,7.92 9,9C9,10.1 10.04,10.5 12.24,11.03C14.36,11.56 17,12.22 17,15C17,16.79 15.53,18.31 13.5,18.82V21H10.5V18.82C8.47,18.31 7,16.79 7,15Z"/>
                  </svg>
                </div>
                <p className="text-white font-medium">Save money automatically</p>
                <p className="text-gray-300 text-sm">Find savings opportunities you're missing</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}