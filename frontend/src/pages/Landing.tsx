/**
 * Landing page for non-authenticated users.
 */
import { useAuth } from '../contexts/AuthContext';
import AuthForm from '../components/AuthForm';

export default function Landing() {
  const { login } = useAuth();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-8 sm:py-16">
        {/* Hero Section */}
        <header className="text-center mb-12 sm:mb-16">
          <h1 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 mb-4 sm:mb-6">
            Fuel Tracker
          </h1>
          <p className="text-lg sm:text-xl text-gray-600 mb-6 sm:mb-8 max-w-2xl mx-auto leading-relaxed">
            Track your fuel consumption, monitor costs, and optimize your driving efficiency 
            with our comprehensive fuel management system.
          </p>
        </header>

        {/* Features Grid */}
        <section aria-labelledby="features-heading" className="mb-12 sm:mb-16">
          <h2 id="features-heading" className="sr-only">Application features</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">⛽</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Track Fuel Entries
              </h3>
              <p className="text-gray-600 leading-relaxed">
                Log every fill-up with detailed information including location, 
                fuel type, and costs.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">📊</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Analyze Consumption
              </h3>
              <p className="text-gray-600 leading-relaxed">
                Get insights into your fuel efficiency, costs per distance, 
                and consumption patterns over time.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">🚗</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Manage Vehicles
              </h3>
              <p className="text-gray-600 leading-relaxed">
                Track multiple vehicles separately and compare their 
                performance and efficiency.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">💰</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Cost Analysis
              </h3>
              <p className="text-gray-600 leading-relaxed">
                Monitor fuel costs, compare prices across different stations, 
                and track spending trends.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">📈</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Visual Reports
              </h3>
              <p className="text-gray-600 leading-relaxed">
                View charts and graphs showing your fuel consumption 
                and cost trends over time.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6 text-center hover:shadow-lg transition-shadow">
              <div className="text-4xl mb-4" aria-hidden="true">🌍</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                Local First
              </h3>
              <p className="text-gray-600 leading-relaxed">
                Your data stays private and secure. No cloud dependencies, 
                everything runs locally on your device.
              </p>
            </div>
          </div>
        </section>

        {/* Auth Form */}
        <section aria-labelledby="auth-section-heading" className="max-w-md mx-auto">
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
  );
}