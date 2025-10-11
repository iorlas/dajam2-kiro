/**
 * Landing page for non-authenticated users.
 */
import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import AuthForm from '../components/AuthForm';

export default function Landing() {
  const { login } = useAuth();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-16">
        {/* Hero Section */}
        <div className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900 mb-6">
            Fuel Tracker
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Track your fuel consumption, monitor costs, and optimize your driving efficiency 
            with our comprehensive fuel management system.
          </p>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-3 gap-8 mb-16">
          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">⛽</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Track Fuel Entries
            </h3>
            <p className="text-gray-600">
              Log every fill-up with detailed information including location, 
              fuel type, and costs.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">📊</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Analyze Consumption
            </h3>
            <p className="text-gray-600">
              Get insights into your fuel efficiency, costs per distance, 
              and consumption patterns over time.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">🚗</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Manage Vehicles
            </h3>
            <p className="text-gray-600">
              Track multiple vehicles separately and compare their 
              performance and efficiency.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">💰</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Cost Analysis
            </h3>
            <p className="text-gray-600">
              Monitor fuel costs, compare prices across different stations, 
              and track spending trends.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">📈</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Visual Reports
            </h3>
            <p className="text-gray-600">
              View charts and graphs showing your fuel consumption 
              and cost trends over time.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">🌍</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">
              Local First
            </h3>
            <p className="text-gray-600">
              Your data stays private and secure. No cloud dependencies, 
              everything runs locally on your device.
            </p>
          </div>
        </div>

        {/* Auth Form */}
        <div className="max-w-md mx-auto">
          <div className="bg-white shadow-lg rounded-lg p-8">
            <h2 className="text-2xl font-bold text-center text-gray-900 mb-6">
              Get Started
            </h2>
            <AuthForm onAuthSuccess={login} />
          </div>
        </div>

        {/* Footer */}
        <div className="text-center mt-16 text-gray-500">
          <p>
            Start tracking your fuel consumption today and take control of your driving costs.
          </p>
        </div>
      </div>
    </div>
  );
}