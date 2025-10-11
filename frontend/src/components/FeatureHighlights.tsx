/**
 * Feature highlights grid with benefit-focused messaging and improved design
 */

import ResponsiveImage from './ResponsiveImage';
import { useScrollAnimation, useStaggeredAnimation } from '../hooks/useScrollAnimation';



interface FeatureHighlight {
  icon: string;
  title: string;
  benefits: string[];
  primaryBenefit: string;
  screenshot?: {
    src: string;
    alt: string;
    description: string;
  };
}

const features: FeatureHighlight[] = [
  {
    icon: '⛽',
    title: 'Never Forget a Fill-Up',
    primaryBenefit: 'Save $200+ per year by tracking every fuel purchase',
    benefits: [
      'Catch fuel efficiency drops early',
      'Identify the cheapest gas stations',
      'Build complete fuel cost history'
    ],
    screenshot: {
      src: '/screenshots/fuel-entry-form.svg',
      alt: 'Fuel entry form showing easy input fields for date, amount, cost, and location',
      description: 'Simple fuel entry form with smart defaults and validation'
    }
  },
  {
    icon: '📊',
    title: 'Discover Hidden Savings',
    primaryBenefit: 'Improve fuel efficiency by 15% with data-driven insights',
    benefits: [
      'Spot consumption patterns instantly',
      'Compare vehicle performance',
      'Track efficiency improvements over time'
    ],
    screenshot: {
      src: '/screenshots/dashboard-analytics.svg',
      alt: 'Dashboard showing fuel consumption charts, cost trends, and efficiency metrics',
      description: 'Comprehensive dashboard with charts showing cost and consumption trends'
    }
  },
  {
    icon: '🚗',
    title: 'Master Multi-Vehicle Management',
    primaryBenefit: 'Compare costs across all your vehicles in one place',
    benefits: [
      'See which vehicle saves you most money',
      'Track maintenance impact on efficiency',
      'Make smarter vehicle decisions'
    ],
    screenshot: {
      src: '/screenshots/vehicle-comparison.svg',
      alt: 'Vehicle management interface showing multiple vehicles with efficiency and cost comparisons',
      description: 'Vehicle comparison view showing efficiency and cost metrics for each vehicle'
    }
  },
  {
    icon: '💰',
    title: 'Take Control of Fuel Costs',
    primaryBenefit: 'Reduce monthly fuel spending by tracking every dollar',
    benefits: [
      'Set and monitor fuel budgets',
      'Find patterns in your spending',
      'Negotiate better with cost data'
    ],
    screenshot: {
      src: '/screenshots/cost-analysis.svg',
      alt: 'Cost analysis screen showing spending patterns, budget tracking, and savings opportunities',
      description: 'Detailed cost analysis with spending patterns and budget tracking'
    }
  },
  {
    icon: '📈',
    title: 'See Progress at a Glance',
    primaryBenefit: 'Visualize savings and efficiency gains instantly',
    benefits: [
      'Celebrate fuel efficiency wins',
      'Share progress with family',
      'Stay motivated with clear trends'
    ],
    screenshot: {
      src: '/screenshots/progress-charts.svg',
      alt: 'Progress charts showing fuel efficiency improvements and cost savings over time',
      description: 'Visual progress tracking with charts showing improvements over time'
    }
  },
  {
    icon: '🔒',
    title: 'Keep Your Data Private',
    primaryBenefit: 'Complete privacy - your fuel data never leaves your device',
    benefits: [
      'No cloud storage or data sharing',
      'Works offline anywhere',
      'You own and control everything'
    ],
    screenshot: {
      src: '/screenshots/privacy-settings.svg',
      alt: 'Privacy settings screen showing local storage options and data control features',
      description: 'Privacy settings demonstrating local-first data storage and control'
    }
  }
];

export default function FeatureHighlights() {
  const { elementRef: headerRef, isVisible: headerVisible } = useScrollAnimation({ threshold: 0.2 });
  const { containerRef: featuresRef, visibleItems } = useStaggeredAnimation(6, 100);

  return (
    <section className="py-12 sm:py-16 lg:py-20 bg-gradient-to-br from-gray-50 to-blue-50" aria-labelledby="features-heading">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div 
          ref={headerRef}
          className={`text-center mb-8 sm:mb-12 animate-fade-in ${headerVisible ? 'visible' : ''}`}
        >
          <h2 id="features-heading" className="text-2xl xs:text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 mb-4">
            Everything You Need to Save on Fuel
          </h2>
          <p className="text-base sm:text-lg lg:text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed px-4">
            Join thousands of drivers who've reduced their fuel costs and improved efficiency 
            with our comprehensive tracking tools.
          </p>
        </div>

        {/* Features Grid */}
        <div 
          ref={featuresRef}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8"
        >
          {features.map((feature, index) => (
            <div
              key={index}
              className={`group bg-white rounded-xl shadow-md hover:shadow-2xl transition-all duration-500 transform hover:-translate-y-3 hover:scale-105 border border-gray-100 overflow-hidden cursor-pointer animate-scale-in ${visibleItems.has(index) ? 'visible' : ''}`}
            >
              {/* Optional Screenshot */}
              {feature.screenshot && (
                <div className="relative h-40 sm:h-48 bg-gray-100">
                  <ResponsiveImage
                    src={feature.screenshot.src}
                    alt={feature.screenshot.alt}
                    className="h-full"
                    sizes="(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 33vw"
                    priority={index < 3} // Prioritize first 3 images
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
                  
                  {/* Screenshot overlay with description */}
                  <div className="absolute bottom-2 left-2 right-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                    <p className="text-white text-xs bg-black/60 rounded px-2 py-1 backdrop-blur-sm">
                      {feature.screenshot.description}
                    </p>
                  </div>
                </div>
              )}

              <div className="p-4 sm:p-6">
                {/* Icon */}
                <div className="text-4xl sm:text-5xl mb-3 sm:mb-4 group-hover:scale-125 group-hover:rotate-12 transition-transform duration-300" aria-hidden="true">
                  {feature.icon}
                </div>

                {/* Title */}
                <h3 className="text-lg sm:text-xl font-bold text-gray-900 mb-2 sm:mb-3 group-hover:text-blue-700 transition-colors duration-300">
                  {feature.title}
                </h3>

                {/* Primary Benefit */}
                <p className="text-base sm:text-lg font-semibold text-blue-600 mb-3 sm:mb-4 leading-snug group-hover:text-blue-700 transition-colors duration-300">
                  {feature.primaryBenefit}
                </p>

                {/* Benefits List */}
                <ul className="space-y-2 mb-4">
                  {feature.benefits.map((benefit, benefitIndex) => (
                    <li key={benefitIndex} className="flex items-start text-gray-600">
                      <svg 
                        className="w-5 h-5 text-green-500 mr-2 mt-0.5 flex-shrink-0" 
                        fill="currentColor" 
                        viewBox="0 0 20 20"
                        aria-hidden="true"
                      >
                        <path 
                          fillRule="evenodd" 
                          d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" 
                          clipRule="evenodd" 
                        />
                      </svg>
                      <span className="text-sm leading-relaxed">{benefit}</span>
                    </li>
                  ))}
                </ul>

                {/* Hover Effect Indicator */}
                <div className="opacity-0 group-hover:opacity-100 transition-all duration-500">
                  <div className="h-1 bg-gradient-to-r from-blue-500 to-orange-500 rounded-full transform scale-x-0 group-hover:scale-x-100 transition-transform duration-500"></div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Bottom CTA */}
        <div className="text-center mt-12">
          <p className="text-lg text-gray-600 mb-6">
            Ready to start saving on fuel costs?
          </p>
          <button 
            onClick={() => {
              const authSection = document.getElementById('auth-section');
              if (authSection) {
                authSection.scrollIntoView({ behavior: 'smooth' });
              }
            }}
            className="group relative inline-flex items-center px-8 py-4 bg-gradient-to-r from-blue-600 to-blue-700 text-white font-semibold rounded-lg hover:from-blue-700 hover:to-blue-800 transform hover:scale-110 hover:-translate-y-1 transition-all duration-300 shadow-lg hover:shadow-2xl overflow-hidden"
          >
            {/* Shine effect */}
            <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -skew-x-12 -translate-x-full group-hover:translate-x-full transition-transform duration-700"></div>
            
            <span className="relative z-10">Start Tracking Today</span>
            <svg className="w-5 h-5 ml-2 relative z-10 group-hover:translate-x-1 transition-transform duration-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
            </svg>
          </button>
        </div>
      </div>
    </section>
  );
}