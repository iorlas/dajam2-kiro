import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Settings from './pages/Settings'
import Vehicles from './pages/Vehicles'
import { FuelEntries } from './pages/FuelEntries'

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={
            <div className="p-4">
              <h1 className="text-2xl font-bold text-gray-900 mb-4">Welcome to Fuel Tracker</h1>
              <p className="text-gray-600 mb-4">
                Track your vehicle's fuel consumption, costs, and efficiency with ease.
              </p>
              <div className="bg-blue-50 border border-blue-200 rounded-md p-4">
                <h2 className="text-lg font-semibold text-blue-900 mb-2">Getting Started</h2>
                <p className="text-blue-800 mb-2">
                  To start using Fuel Tracker, visit the Settings page to create an account and configure your preferences.
                </p>
                <div className="space-x-3">
                  <a 
                    href="/settings" 
                    className="inline-block bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
                  >
                    Go to Settings
                  </a>
                  <a 
                    href="/vehicles" 
                    className="inline-block bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700"
                  >
                    Manage Vehicles
                  </a>
                  <a 
                    href="/fuel-entries" 
                    className="inline-block bg-purple-600 text-white px-4 py-2 rounded-md hover:bg-purple-700"
                  >
                    Fuel Entries
                  </a>
                </div>
              </div>
            </div>
          } />
          <Route path="/vehicles" element={<Vehicles />} />
          <Route path="/fuel-entries" element={<FuelEntries />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </Layout>
    </Router>
  )
}

export default App