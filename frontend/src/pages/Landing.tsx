/**
 * Landing page for non-authenticated users.
 */
import { useAuth } from '../contexts/AuthContext';
import AuthForm from '../components/AuthForm';
import HeroSection from '../components/HeroSection';
import ProblemSection from '../components/ProblemSection';
import FeatureShowcase from '../components/FeatureShowcase';
import FeatureHighlights from '../components/FeatureHighlights';
import TrustSection from '../components/TrustSection';
import SocialProofSection from '../components/SocialProofSection';
import FinalCTASection from '../components/FinalCTASection';
import Header from '../components/Header';
import { useImagePreloader } from '../components/ResponsiveImage';
import ImagePerformanceMonitor, { CoreWebVitalsMonitor } from '../components/ImagePerformanceMonitor';

export default function Landing() {
  const { login } = useAuth();

  // Preload critical images for better performance
  useImagePreloader([
    '/screenshots/fuel-entry-form.svg',
    '/screenshots/dashboard-analytics.svg',
    '/screenshots/cost-analysis.svg'
  ], true);

  const scrollToAuth = () => {
    const authSection = document.getElementById('auth-section');
    if (authSection) {
      authSection.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <div className="min-h-screen">
      {/* Header with Sign Up/Sign In */}
      <Header onSignIn={scrollToAuth} />

      {/* Enhanced Hero Section */}
      <HeroSection onGetStarted={scrollToAuth} />

      {/* Problem Statement Section */}
      <div id="how-it-works">
        <ProblemSection />
      </div>

      {/* Feature Showcase Section */}
      <div id="features">
        <FeatureShowcase />
      </div>

      {/* Trust and Privacy Section */}
      <div id="privacy">
        <TrustSection />
      </div>

      {/* Social Proof Section */}
      <div id="social-proof">
        <SocialProofSection />
      </div>

      {/* Feature Highlights Grid */}
      <FeatureHighlights />

      {/* Final Call-to-Action Section */}
      <FinalCTASection onGetStarted={scrollToAuth} />

      {/* Main Content */}
      <div className="bg-gradient-to-br from-blue-50 to-indigo-100 relative">
        {/* Smooth transition from dark to light */}
        <div className="absolute top-0 left-0 right-0 h-32 bg-gradient-to-b from-gray-900 to-transparent"></div>
        <div className="container mx-auto px-4 py-8 sm:py-16 relative z-10">

        {/* Auth Form */}
        <section id="auth-section" aria-labelledby="auth-section-heading" className="max-w-md mx-auto">
          <div className="bg-white shadow-lg rounded-lg p-6 sm:p-8">
            <h2 id="auth-section-heading" className="text-2xl font-bold text-center text-gray-900 mb-6">
              Get Started
            </h2>
            <AuthForm onAuthSuccess={login} />
          </div>
        </section>

          {/* Footer */}
          <footer className="text-center mt-12 sm:mt-16 text-gray-500">
            <p className="leading-relaxed">
              Start tracking your fuel consumption today and take control of your driving costs.
            </p>
          </footer>
        </div>
      </div>

      {/* Development Performance Monitors */}
      <ImagePerformanceMonitor />
      <CoreWebVitalsMonitor />
    </div>
  );
}