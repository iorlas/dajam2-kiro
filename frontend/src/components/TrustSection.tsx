/**
 * Trust and Privacy section component for the landing page.
 * Emphasizes local-first data storage and privacy benefits.
 */
import React from 'react';
import { useScrollAnimation } from '../hooks/useScrollAnimation';

interface PrivacyFeature {
  icon: string;
  title: string;
  description: string;
  benefit: string;
}

interface CredibilityFeature {
  icon: string;
  title: string;
  description: string;
}

const TrustSection: React.FC = () => {
  const { elementRef: headerRef, isVisible: headerVisible } = useScrollAnimation({ threshold: 0.2 });
  const { elementRef: featuresRef, isVisible: featuresVisible } = useScrollAnimation({ threshold: 0.3, delay: 200 });

  const privacyFeatures: PrivacyFeature[] = [
    {
      icon: '🔒',
      title: 'Local-First Storage',
      description: 'All your fuel tracking data is stored directly on your device. No cloud servers, no external databases.',
      benefit: 'Complete control over your personal driving data'
    },
    {
      icon: '🛡️',
      title: 'Zero Data Sharing',
      description: 'We never collect, transmit, or share your information with third parties. Your data never leaves your device.',
      benefit: 'Absolute privacy protection for your driving habits'
    },
    {
      icon: '📱',
      title: 'Offline Capabilities',
      description: 'Track fuel entries, view statistics, and manage vehicles without any internet connection required.',
      benefit: 'Works anywhere, anytime - no connectivity dependencies'
    }
  ];

  const trustIndicators = [
    'No Third-Party Access',
    'No Data Collection',
    'No Internet Required',
    'Open Source Transparency'
  ];

  const credibilityFeatures: CredibilityFeature[] = [
    {
      icon: '🔧',
      title: 'Professional Development',
      description: 'Built with modern web technologies and best practices for reliability and performance.'
    },
    {
      icon: '🧪',
      title: 'Thoroughly Tested',
      description: 'All calculation logic is extensively tested to ensure accurate fuel tracking and statistics.'
    },
    {
      icon: '🔄',
      title: 'Regular Updates',
      description: 'Continuously improved with bug fixes and new features based on user feedback.'
    },
    {
      icon: '📖',
      title: 'Transparent Code',
      description: 'Open source development means you can verify exactly how your data is handled.'
    }
  ];

  return (
    <section className="bg-gradient-to-br from-green-50 to-emerald-100 py-12 sm:py-16 lg:py-20 xl:py-24" aria-labelledby="trust-heading">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div 
          ref={headerRef}
          className={`text-center mb-8 sm:mb-12 lg:mb-16 animate-fade-in ${headerVisible ? 'visible' : ''}`}
        >
          <div className="flex justify-center mb-6">
            <div className="bg-green-100 rounded-full p-4">
              <div className="text-4xl" aria-hidden="true">🔐</div>
            </div>
          </div>
          <h2 id="trust-heading" className="text-2xl xs:text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 mb-4">
            Your Data Stays Yours
          </h2>
          <p className="text-base sm:text-lg lg:text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed px-4">
            Built with privacy by design. Unlike other fuel tracking apps, we believe your driving data 
            should remain private and under your complete control.
          </p>
        </div>

        {/* Privacy Features Grid */}
        <div 
          ref={featuresRef}
          className={`grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8 mb-8 sm:mb-12 animate-fade-in ${featuresVisible ? 'visible' : ''}`}
        >
          {privacyFeatures.map((feature, index) => (
            <div 
              key={index}
              className="group bg-white rounded-xl shadow-lg p-6 sm:p-8 text-center hover:shadow-2xl transition-all duration-500 hover:-translate-y-3 hover:scale-105 cursor-pointer relative overflow-hidden"
            >
              {/* Hover glow effect */}
              <div className="absolute inset-0 bg-gradient-to-br from-green-400/20 to-emerald-500/20 rounded-xl opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              
              {/* Animated border */}
              <div className="absolute inset-0 rounded-xl border-2 border-transparent group-hover:border-green-300 transition-colors duration-300"></div>
              
              <div className="relative z-10">
                <div className="text-4xl sm:text-5xl mb-4 sm:mb-6 group-hover:scale-110 group-hover:rotate-6 transition-transform duration-300" aria-hidden="true">{feature.icon}</div>
                <h3 className="text-lg sm:text-xl font-semibold text-gray-900 mb-3 sm:mb-4 group-hover:text-green-700 transition-colors duration-300">
                  {feature.title}
                </h3>
                <p className="text-sm sm:text-base text-gray-600 mb-3 sm:mb-4 leading-relaxed group-hover:text-gray-700 transition-colors duration-300">
                  {feature.description}
                </p>
                <div className="bg-green-50 rounded-lg p-3 border-l-4 border-green-400 group-hover:bg-green-100 group-hover:border-green-500 transition-all duration-300">
                  <p className="text-sm font-medium text-green-800 group-hover:text-green-900 transition-colors duration-300">
                    ✓ {feature.benefit}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Trust Indicators */}
        <div className="bg-white rounded-xl shadow-lg p-8 sm:p-12">
          <div className="text-center mb-8">
            <h3 className="text-2xl font-bold text-gray-900 mb-4">
              Privacy Guarantees
            </h3>
            <p className="text-gray-600 max-w-2xl mx-auto">
              We've designed this application from the ground up to respect your privacy. 
              Here's what that means in practice:
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            {trustIndicators.map((indicator, index) => (
              <div 
                key={index}
                className="group flex items-center justify-center bg-green-50 rounded-lg p-4 border border-green-200 hover:bg-green-100 hover:border-green-300 hover:shadow-md hover:scale-105 transition-all duration-300 cursor-pointer"
              >
                <div className="text-green-600 mr-3 group-hover:scale-110 transition-transform duration-300" aria-hidden="true">🛡️</div>
                <span className="font-medium text-green-800 text-center group-hover:text-green-900 transition-colors duration-300">
                  {indicator}
                </span>
              </div>
            ))}
          </div>

          {/* Additional Privacy Information */}
          <div className="mt-8 bg-gray-50 rounded-lg p-6">
            <div className="flex items-start">
              <div className="text-2xl mr-4 mt-1" aria-hidden="true">ℹ️</div>
              <div>
                <h4 className="font-semibold text-gray-900 mb-2">
                  How Local-First Works
                </h4>
                <p className="text-gray-600 leading-relaxed">
                  When you track fuel entries or view statistics, everything happens directly on your device. 
                  There are no servers to hack, no accounts to compromise, and no data to leak. 
                  Your fuel tracking data is as private as the files on your computer.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Credibility and Reliability Section */}
        <div className="mt-16 bg-white rounded-xl shadow-lg p-8 sm:p-12">
          <div className="text-center mb-8">
            <div className="flex justify-center mb-4">
              <div className="bg-blue-100 rounded-full p-3">
                <div className="text-3xl" aria-hidden="true">⭐</div>
              </div>
            </div>
            <h3 className="text-2xl font-bold text-gray-900 mb-4">
              Built for Reliability
            </h3>
            <p className="text-gray-600 max-w-2xl mx-auto">
              We take your fuel tracking seriously. This application is built with professional-grade 
              development practices to ensure accuracy, reliability, and long-term stability.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {credibilityFeatures.map((feature, index) => (
              <div 
                key={index}
                className="group text-center p-6 bg-blue-50 rounded-lg border border-blue-200 hover:bg-blue-100 hover:border-blue-300 hover:shadow-lg hover:scale-105 hover:-translate-y-2 transition-all duration-300 cursor-pointer"
              >
                <div className="text-3xl mb-3 group-hover:scale-110 group-hover:rotate-12 transition-transform duration-300" aria-hidden="true">{feature.icon}</div>
                <h4 className="font-semibold text-gray-900 mb-2 text-sm group-hover:text-blue-700 transition-colors duration-300">
                  {feature.title}
                </h4>
                <p className="text-gray-600 text-sm leading-relaxed group-hover:text-gray-700 transition-colors duration-300">
                  {feature.description}
                </p>
              </div>
            ))}
          </div>

          {/* Security Badges */}
          <div className="bg-gradient-to-r from-green-50 to-blue-50 rounded-lg p-6 border border-green-200">
            <div className="flex flex-col sm:flex-row items-center justify-between">
              <div className="flex items-center mb-4 sm:mb-0">
                <div className="text-2xl mr-3" aria-hidden="true">🔐</div>
                <div>
                  <h4 className="font-semibold text-gray-900">Security First</h4>
                  <p className="text-gray-600 text-sm">No external connections • Local data only</p>
                </div>
              </div>
              <div className="flex items-center">
                <div className="text-2xl mr-3" aria-hidden="true">🛡️</div>
                <div>
                  <h4 className="font-semibold text-gray-900">Privacy Protected</h4>
                  <p className="text-gray-600 text-sm">Zero tracking • No analytics • No cookies</p>
                </div>
              </div>
            </div>
          </div>

          {/* Final Trust Statement */}
          <div className="mt-8 text-center">
            <div className="inline-flex items-center bg-green-100 rounded-full px-6 py-3 border border-green-300">
              <div className="text-green-600 mr-2" aria-hidden="true">✓</div>
              <span className="font-medium text-green-800">
                100% Local • 100% Private • 100% Yours
              </span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default TrustSection;