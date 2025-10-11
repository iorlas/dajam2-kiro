/**
 * Interactive feature demonstration section with realistic screenshots and sample data
 */
import { useScrollAnimation } from '../hooks/useScrollAnimation';

interface DemoMetric {
  label: string;
  value: string;
  trend: 'up' | 'down';
  color: 'green' | 'blue' | 'orange';
}

interface FeatureDemo {
  title: string;
  benefit: string;
  description: string;
  metrics: DemoMetric[];
  screenshot: React.ReactNode;
  imagePosition: 'left' | 'right';
}

export default function FeatureShowcase() {
  const { elementRef: headerRef, isVisible: headerVisible } = useScrollAnimation({ threshold: 0.2 });

  const features: FeatureDemo[] = [
    {
      title: "Smart Dashboard Analytics",
      benefit: "See your fuel spending patterns at a glance",
      description: "Get instant insights into your monthly fuel costs, efficiency trends, and potential savings. Our dashboard shows you exactly where your money goes and how to optimize your driving habits.",
      imagePosition: 'right',
      metrics: [
        { label: "Monthly savings", value: "$47.50", trend: 'down', color: 'green' },
        { label: "Efficiency improvement", value: "15%", trend: 'up', color: 'blue' },
        { label: "Cost per mile", value: "$0.08", trend: 'down', color: 'green' }
      ],
      screenshot: (
        <div className="bg-white rounded-2xl shadow-2xl p-6 max-w-lg mx-auto">
          {/* Dashboard Header */}
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-gray-900">Fuel Dashboard</h3>
            <div className="flex items-center space-x-2">
              <span className="w-3 h-3 bg-green-400 rounded-full"></span>
              <span className="text-sm text-gray-600">Live tracking</span>
            </div>
          </div>
          
          {/* Monthly Summary Cards */}
          <div className="grid grid-cols-2 gap-4 mb-6">
            <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-4">
              <div className="flex items-center justify-between mb-2">
                <span className="text-2xl">⛽</span>
                <span className="text-xs text-green-600 bg-green-100 px-2 py-1 rounded-full">↓ $47</span>
              </div>
              <p className="text-sm text-gray-600">Total Spent</p>
              <p className="text-2xl font-bold text-gray-900">$127.50</p>
              <p className="text-xs text-gray-500">vs $175 last month</p>
            </div>
            
            <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-xl p-4">
              <div className="flex items-center justify-between mb-2">
                <span className="text-2xl">📊</span>
                <span className="text-xs text-blue-600 bg-blue-100 px-2 py-1 rounded-full">↑ 15%</span>
              </div>
              <p className="text-sm text-gray-600">Avg Efficiency</p>
              <p className="text-2xl font-bold text-gray-900">7.2L</p>
              <p className="text-xs text-gray-500">per 100km</p>
            </div>
          </div>
          
          {/* Recent Entries */}
          <div className="space-y-3">
            <h4 className="font-semibold text-gray-900 text-sm">Recent Fill-ups</h4>
            <div className="space-y-2">
              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center space-x-3">
                  <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center">
                    <span className="text-sm">🚗</span>
                  </div>
                  <div>
                    <p className="font-medium text-gray-900 text-sm">Shell Station</p>
                    <p className="text-xs text-gray-600">45.2L • $1.42/L</p>
                  </div>
                </div>
                <p className="font-semibold text-gray-900">$64.18</p>
              </div>
              
              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center space-x-3">
                  <div className="w-8 h-8 bg-orange-100 rounded-full flex items-center justify-center">
                    <span className="text-sm">⛽</span>
                  </div>
                  <div>
                    <p className="font-medium text-gray-900 text-sm">Petro-Canada</p>
                    <p className="text-xs text-gray-600">38.7L • $1.39/L</p>
                  </div>
                </div>
                <p className="font-semibold text-gray-900">$53.79</p>
              </div>
            </div>
          </div>
        </div>
      )
    },
    {
      title: "Detailed Statistics & Trends",
      benefit: "Understand your fuel consumption patterns over time",
      description: "Track your efficiency trends, identify the most cost-effective gas stations, and see how your driving habits impact your wallet. Our detailed analytics help you make smarter fuel decisions.",
      imagePosition: 'left',
      metrics: [
        { label: "Best station savings", value: "$0.12/L", trend: 'down', color: 'green' },
        { label: "Efficiency trend", value: "↗ Improving", trend: 'up', color: 'blue' },
        { label: "Annual projection", value: "$1,530", trend: 'down', color: 'orange' }
      ],
      screenshot: (
        <div className="bg-white rounded-2xl shadow-2xl p-6 max-w-lg mx-auto">
          {/* Statistics Header */}
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-gray-900">Statistics</h3>
            <select className="text-sm border border-gray-300 rounded-lg px-3 py-1">
              <option>Last 3 months</option>
            </select>
          </div>
          
          {/* Chart Placeholder */}
          <div className="bg-gradient-to-br from-blue-50 to-indigo-100 rounded-xl p-4 mb-6">
            <div className="flex items-center justify-between mb-3">
              <span className="text-sm font-medium text-gray-700">Fuel Efficiency Trend</span>
              <span className="text-xs text-green-600 bg-green-100 px-2 py-1 rounded-full">↑ 15% better</span>
            </div>
            
            {/* Simple chart visualization */}
            <div className="flex items-end space-x-2 h-24">
              <div className="bg-blue-300 w-4 h-16 rounded-t"></div>
              <div className="bg-blue-400 w-4 h-18 rounded-t"></div>
              <div className="bg-blue-500 w-4 h-20 rounded-t"></div>
              <div className="bg-blue-600 w-4 h-22 rounded-t"></div>
              <div className="bg-green-500 w-4 h-24 rounded-t"></div>
              <div className="bg-green-600 w-4 h-24 rounded-t"></div>
            </div>
            <div className="flex justify-between text-xs text-gray-500 mt-2">
              <span>Jan</span>
              <span>Feb</span>
              <span>Mar</span>
              <span>Apr</span>
              <span>May</span>
              <span>Jun</span>
            </div>
          </div>
          
          {/* Station Comparison */}
          <div className="space-y-3">
            <h4 className="font-semibold text-gray-900 text-sm">Best Value Stations</h4>
            <div className="space-y-2">
              <div className="flex items-center justify-between p-3 bg-green-50 border border-green-200 rounded-lg">
                <div className="flex items-center space-x-3">
                  <div className="w-8 h-8 bg-green-100 rounded-full flex items-center justify-center">
                    <span className="text-sm">🏆</span>
                  </div>
                  <div>
                    <p className="font-medium text-gray-900 text-sm">Costco Gas</p>
                    <p className="text-xs text-green-600">Saves $0.12/L on average</p>
                  </div>
                </div>
                <p className="font-semibold text-green-700">$1.31/L</p>
              </div>
              
              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center space-x-3">
                  <div className="w-8 h-8 bg-gray-100 rounded-full flex items-center justify-center">
                    <span className="text-sm">⛽</span>
                  </div>
                  <div>
                    <p className="font-medium text-gray-900 text-sm">Shell Station</p>
                    <p className="text-xs text-gray-600">Premium location</p>
                  </div>
                </div>
                <p className="font-semibold text-gray-900">$1.42/L</p>
              </div>
            </div>
          </div>
        </div>
      )
    },
    {
      title: "Smart Fuel Entry Tracking",
      benefit: "Log fill-ups quickly with intelligent suggestions",
      description: "Our streamlined entry system learns from your patterns and suggests likely values. Track odometer readings, fuel amounts, and costs with just a few taps, making fuel logging effortless.",
      imagePosition: 'right',
      metrics: [
        { label: "Entry time", value: "< 30 sec", trend: 'down', color: 'blue' },
        { label: "Auto-suggestions", value: "85%", trend: 'up', color: 'green' },
        { label: "Data accuracy", value: "99.2%", trend: 'up', color: 'orange' }
      ],
      screenshot: (
        <div className="bg-white rounded-2xl shadow-2xl p-6 max-w-lg mx-auto">
          {/* Form Header */}
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-gray-900">Add Fuel Entry</h3>
            <button className="text-blue-600 text-sm font-medium">Quick Fill</button>
          </div>
          
          {/* Vehicle Selection */}
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">Vehicle</label>
            <div className="flex items-center space-x-3 p-3 bg-blue-50 border border-blue-200 rounded-lg">
              <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                <span className="text-lg">🚗</span>
              </div>
              <div>
                <p className="font-medium text-gray-900">2019 Honda Civic</p>
                <p className="text-sm text-gray-600">Last: 45,234 km</p>
              </div>
            </div>
          </div>
          
          {/* Form Fields */}
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Odometer (km)</label>
                <input 
                  type="text" 
                  value="45,687"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                  readOnly
                />
                <p className="text-xs text-green-600 mt-1">+453 km since last fill</p>
              </div>
              
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Fuel Amount (L)</label>
                <input 
                  type="text" 
                  value="42.3"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                  readOnly
                />
              </div>
            </div>
            
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Price per Liter</label>
                <input 
                  type="text" 
                  value="$1.39"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                  readOnly
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Total Cost</label>
                <input 
                  type="text" 
                  value="$58.80"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg bg-gray-50"
                  readOnly
                />
              </div>
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Station</label>
              <select className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500">
                <option>Petro-Canada - Main St</option>
                <option>Shell - Highway 401</option>
                <option>Costco Gas - Waterloo</option>
              </select>
            </div>
          </div>
          
          {/* Calculated Efficiency */}
          <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-900">Calculated Efficiency</p>
                <p className="text-xs text-gray-600">Based on this fill-up</p>
              </div>
              <div className="text-right">
                <p className="text-lg font-bold text-green-700">6.8 L/100km</p>
                <p className="text-xs text-green-600">↑ 0.3L better than average</p>
              </div>
            </div>
          </div>
          
          {/* Action Buttons */}
          <div className="flex space-x-3 mt-6">
            <button className="flex-1 bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 transition-colors">
              Save Entry
            </button>
            <button className="px-6 py-3 border border-gray-300 text-gray-700 rounded-lg font-medium hover:bg-gray-50 transition-colors">
              Cancel
            </button>
          </div>
        </div>
      )
    }
  ];

  return (
    <section className="relative bg-gradient-to-br from-gray-50 via-white to-blue-50 py-16 sm:py-20 overflow-hidden">
      {/* Background Pattern */}
      <div className="absolute inset-0 opacity-5">
        <svg className="w-full h-full" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <pattern id="feature-pattern" x="0" y="0" width="20" height="20" patternUnits="userSpaceOnUse">
              <circle cx="10" cy="10" r="1" fill="currentColor"/>
              <circle cx="5" cy="15" r="0.5" fill="currentColor"/>
              <circle cx="15" cy="5" r="0.5" fill="currentColor"/>
            </pattern>
          </defs>
          <rect width="100" height="100" fill="url(#feature-pattern)" className="text-blue-600"/>
        </svg>
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div 
          ref={headerRef}
          className={`text-center mb-16 animate-fade-in ${headerVisible ? 'visible' : ''}`}
        >
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 leading-tight mb-6">
            See your fuel data
            <span className="block text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-orange-500">
              come to life
            </span>
          </h2>
          <p className="text-lg sm:text-xl text-gray-600 leading-relaxed max-w-3xl mx-auto">
            Experience the power of detailed fuel tracking with real screenshots and data from actual users. 
            See exactly how our app transforms your driving insights.
          </p>
        </div>

        {/* Feature Demonstrations */}
        <div className="space-y-20 lg:space-y-32">
          {features.map((feature, index) => {
            const { elementRef: featureRef, isVisible: featureVisible } = useScrollAnimation({ 
              threshold: 0.3, 
              delay: index * 200 
            });
            
            return (
              <div 
                key={index}
                ref={featureRef}
                className={`group grid grid-cols-1 lg:grid-cols-2 gap-8 lg:gap-16 items-center animate-fade-in ${featureVisible ? 'visible' : ''} ${
                  feature.imagePosition === 'left' ? 'lg:grid-flow-col-dense' : ''
                }`}
              >
              {/* Content Column */}
              <div className={`space-y-6 transform transition-all duration-700 group-hover:translate-x-2 ${feature.imagePosition === 'left' ? 'lg:col-start-2 group-hover:lg:-translate-x-2' : ''}`}>
                <div className="space-y-4">
                  <h3 className="text-2xl sm:text-3xl lg:text-4xl font-bold text-gray-900 leading-tight transition-colors duration-300 group-hover:text-blue-700">
                    {feature.title}
                  </h3>
                  <p className="text-lg sm:text-xl font-semibold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-orange-500 transition-all duration-300 group-hover:from-orange-500 group-hover:to-blue-600">
                    {feature.benefit}
                  </p>
                  <p className="text-gray-600 leading-relaxed text-lg transition-colors duration-300 group-hover:text-gray-700">
                    {feature.description}
                  </p>
                  
                  {/* Interactive Feature Highlights */}
                  <div className="flex flex-wrap gap-2 mt-4">
                    <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-blue-100 text-blue-800 transition-all duration-300 hover:bg-blue-200 hover:scale-105 cursor-pointer">
                      <svg className="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                      Real-time updates
                    </span>
                    <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-green-100 text-green-800 transition-all duration-300 hover:bg-green-200 hover:scale-105 cursor-pointer">
                      <svg className="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M12 7a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0V8.414l-4.293 4.293a1 1 0 01-1.414 0L8 10.414l-4.293 4.293a1 1 0 01-1.414-1.414l5-5a1 1 0 011.414 0L11 10.586 14.586 7H12z" clipRule="evenodd" />
                      </svg>
                      Smart analytics
                    </span>
                    <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-orange-100 text-orange-800 transition-all duration-300 hover:bg-orange-200 hover:scale-105 cursor-pointer">
                      <svg className="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
                        <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z" />
                      </svg>
                      Easy to use
                    </span>
                  </div>
                </div>

                {/* Interactive Metrics Grid */}
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                  {feature.metrics.map((metric, metricIndex) => (
                    <div 
                      key={metricIndex}
                      className="group/metric bg-white rounded-xl p-4 shadow-md hover:shadow-xl transition-all duration-500 hover:scale-110 hover:-translate-y-2 border border-gray-100 hover:border-blue-200 cursor-pointer relative overflow-hidden"
                    >
                      {/* Animated background gradient */}
                      <div className="absolute inset-0 bg-gradient-to-br from-blue-50 to-orange-50 opacity-0 group-hover/metric:opacity-100 transition-opacity duration-500"></div>
                      
                      {/* Shine effect */}
                      <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/40 to-transparent -skew-x-12 -translate-x-full group-hover/metric:translate-x-full transition-transform duration-700"></div>
                      <div className="relative z-10">
                        <div className="flex items-center justify-between mb-3">
                          <div className={`w-10 h-10 rounded-full flex items-center justify-center transition-all duration-300 group-hover/metric:scale-110 group-hover/metric:rotate-12 ${
                            metric.color === 'green' ? 'bg-green-100 group-hover/metric:bg-green-200' :
                            metric.color === 'blue' ? 'bg-blue-100 group-hover/metric:bg-blue-200' : 'bg-orange-100 group-hover/metric:bg-orange-200'
                          }`}>
                            {metric.trend === 'up' ? (
                              <svg className={`w-5 h-5 transition-colors duration-300 ${
                                metric.color === 'green' ? 'text-green-600 group-hover/metric:text-green-700' :
                                metric.color === 'blue' ? 'text-blue-600 group-hover/metric:text-blue-700' : 'text-orange-600 group-hover/metric:text-orange-700'
                              }`} fill="currentColor" viewBox="0 0 20 20">
                                <path fillRule="evenodd" d="M3.293 9.707a1 1 0 010-1.414l6-6a1 1 0 011.414 0l6 6a1 1 0 01-1.414 1.414L11 5.414V17a1 1 0 11-2 0V5.414L4.707 9.707a1 1 0 01-1.414 0z" clipRule="evenodd" />
                              </svg>
                            ) : (
                              <svg className={`w-5 h-5 transition-colors duration-300 ${
                                metric.color === 'green' ? 'text-green-600 group-hover/metric:text-green-700' :
                                metric.color === 'blue' ? 'text-blue-600 group-hover/metric:text-blue-700' : 'text-orange-600 group-hover/metric:text-orange-700'
                              }`} fill="currentColor" viewBox="0 0 20 20">
                                <path fillRule="evenodd" d="M16.707 10.293a1 1 0 010 1.414l-6 6a1 1 0 01-1.414 0l-6-6a1 1 0 111.414-1.414L9 14.586V3a1 1 0 012 0v11.586l4.293-4.293a1 1 0 011.414 0z" clipRule="evenodd" />
                              </svg>
                            )}
                          </div>
                          
                          {/* Pulse indicator */}
                          <div className={`w-3 h-3 rounded-full animate-pulse ${
                            metric.color === 'green' ? 'bg-green-400' :
                            metric.color === 'blue' ? 'bg-blue-400' : 'bg-orange-400'
                          }`}></div>
                        </div>
                        
                        <p className="text-sm text-gray-600 mb-2 transition-colors duration-300 group-hover/metric:text-gray-700 font-medium">
                          {metric.label}
                        </p>
                        
                        <p className={`text-2xl font-bold transition-all duration-300 group-hover/metric:scale-110 ${
                          metric.color === 'green' ? 'text-green-700 group-hover/metric:text-green-800' :
                          metric.color === 'blue' ? 'text-blue-700 group-hover/metric:text-blue-800' : 'text-orange-700 group-hover/metric:text-orange-800'
                        }`}>
                          {metric.value}
                        </p>
                        
                        {/* Progress bar animation */}
                        <div className="mt-3 h-1 bg-gray-200 rounded-full overflow-hidden">
                          <div className={`h-full rounded-full transition-all duration-1000 group-hover/metric:w-full ${
                            metric.color === 'green' ? 'bg-green-500 w-3/4' :
                            metric.color === 'blue' ? 'bg-blue-500 w-4/5' : 'bg-orange-500 w-2/3'
                          }`}></div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Interactive Screenshot Column */}
              <div className={`relative ${feature.imagePosition === 'left' ? 'lg:col-start-1' : ''}`}>
                <div className="group/screenshot relative transform transition-all duration-700 hover:scale-105 hover:-rotate-1">
                  {/* Multi-layer glow effects */}
                  <div className="absolute -inset-6 bg-gradient-to-r from-blue-600/30 to-orange-500/30 rounded-3xl blur-2xl opacity-0 group-hover/screenshot:opacity-100 transition-opacity duration-700"></div>
                  <div className="absolute -inset-4 bg-gradient-to-r from-blue-400/20 to-orange-400/20 rounded-2xl blur-xl opacity-0 group-hover/screenshot:opacity-100 transition-opacity duration-500 delay-100"></div>
                  
                  {/* Screenshot container with enhanced interactivity */}
                  <div className="relative transform transition-all duration-500 group-hover/screenshot:translate-y-2">
                    {feature.screenshot}
                  </div>
                  
                  {/* Multiple floating indicators with staggered animations */}
                  <div className="absolute -top-6 -right-6 bg-white rounded-full shadow-xl p-4 transform rotate-12 group-hover/screenshot:rotate-0 group-hover/screenshot:scale-110 transition-all duration-500">
                    <div className="w-8 h-8 bg-green-100 rounded-full flex items-center justify-center">
                      <svg className="w-5 h-5 text-green-600 animate-pulse" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                    </div>
                  </div>
                  
                  <div className="absolute -bottom-4 -left-4 bg-white rounded-full shadow-xl p-3 transform -rotate-12 group-hover/screenshot:rotate-0 group-hover/screenshot:scale-110 transition-all duration-500 delay-100">
                    <div className="w-6 h-6 bg-blue-100 rounded-full flex items-center justify-center">
                      <svg className="w-4 h-4 text-blue-600" fill="currentColor" viewBox="0 0 20 20">
                        <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                  </div>
                  
                  <div className="absolute top-1/2 -left-6 bg-white rounded-full shadow-xl p-3 transform rotate-6 group-hover/screenshot:rotate-0 group-hover/screenshot:scale-110 transition-all duration-500 delay-200">
                    <div className="w-6 h-6 bg-orange-100 rounded-full flex items-center justify-center">
                      <svg className="w-4 h-4 text-orange-600" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M11.49 3.17c-.38-1.56-2.6-1.56-2.98 0a1.532 1.532 0 01-2.286.948c-1.372-.836-2.942.734-2.106 2.106.54.886.061 2.042-.947 2.287-1.561.379-1.561 2.6 0 2.978a1.532 1.532 0 01.947 2.287c-.836 1.372.734 2.942 2.106 2.106a1.532 1.532 0 012.287.947c.379 1.561 2.6 1.561 2.978 0a1.533 1.533 0 012.287-.947c1.372.836 2.942-.734 2.106-2.106a1.533 1.533 0 01.947-2.287c1.561-.379 1.561-2.6 0-2.978a1.532 1.532 0 01-.947-2.287c.836-1.372-.734-2.942-2.106-2.106a1.532 1.532 0 01-2.287-.947zM10 13a3 3 0 100-6 3 3 0 000 6z" clipRule="evenodd" />
                      </svg>
                    </div>
                  </div>
                  
                  {/* Interactive tooltip on hover */}
                  <div className="absolute top-0 left-1/2 transform -translate-x-1/2 -translate-y-full opacity-0 group-hover/screenshot:opacity-100 transition-all duration-300 delay-300">
                    <div className="bg-gray-900 text-white px-4 py-2 rounded-lg text-sm font-medium whitespace-nowrap">
                      Click to explore features
                      <div className="absolute top-full left-1/2 transform -translate-x-1/2 w-0 h-0 border-l-4 border-r-4 border-t-4 border-transparent border-t-gray-900"></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            );
          })}
        </div>

        {/* Enhanced Mobile Interface Demonstrations */}
        <div className="mt-20 lg:mt-32">
          <div className="text-center mb-16">
            <h3 className="text-2xl sm:text-3xl lg:text-4xl font-bold text-gray-900 mb-6">
              Designed for
              <span className="block text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-orange-500">
                mobile-first
              </span>
            </h3>
            <p className="text-lg text-gray-600 max-w-3xl mx-auto leading-relaxed">
              Whether you're at the gas station on your phone or reviewing data on your computer, 
              our responsive design ensures a seamless experience with touch-friendly interfaces and optimized layouts.
            </p>
          </div>

          {/* Mobile Features Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-16">
            {/* Touch-Friendly Interface */}
            <div className="group bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl transition-all duration-500 hover:scale-105 hover:-translate-y-2">
              <div className="text-center mb-6">
                <div className="w-16 h-16 bg-gradient-to-br from-blue-100 to-blue-200 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform duration-300">
                  <svg className="w-8 h-8 text-blue-600" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M9,11H7l1.5-3.5L10,11H9V22H7V11M17,11H15l1.5-3.5L18,11H17V22H15V11M12,2A2,2 0 0,1 14,4C14,5.11 13.1,6 12,6A2,2 0 0,1 10,4A2,2 0 0,1 12,2Z"/>
                  </svg>
                </div>
                <h4 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-blue-700 transition-colors duration-300">
                  Touch-Optimized
                </h4>
                <p className="text-gray-600 text-sm leading-relaxed">
                  Large tap targets, swipe gestures, and intuitive touch interactions designed for one-handed use at the gas station.
                </p>
              </div>
              
              {/* Touch demo */}
              <div className="bg-gray-50 rounded-xl p-4">
                <div className="flex items-center justify-between mb-3">
                  <span className="text-xs font-medium text-gray-700">Quick Entry</span>
                  <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                </div>
                <div className="space-y-2">
                  <button className="w-full bg-blue-600 text-white py-3 rounded-lg text-sm font-medium transform transition-all duration-200 hover:bg-blue-700 active:scale-95">
                    📱 Tap to Add Fill-up
                  </button>
                  <div className="grid grid-cols-2 gap-2">
                    <button className="bg-gray-200 text-gray-700 py-2 rounded-lg text-xs font-medium hover:bg-gray-300 transition-colors duration-200">
                      Quick $50
                    </button>
                    <button className="bg-gray-200 text-gray-700 py-2 rounded-lg text-xs font-medium hover:bg-gray-300 transition-colors duration-200">
                      Full Tank
                    </button>
                  </div>
                </div>
              </div>
            </div>

            {/* Responsive Layout */}
            <div className="group bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl transition-all duration-500 hover:scale-105 hover:-translate-y-2">
              <div className="text-center mb-6">
                <div className="w-16 h-16 bg-gradient-to-br from-green-100 to-green-200 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform duration-300">
                  <svg className="w-8 h-8 text-green-600" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M4,6H20V16H4M20,18A2,2 0 0,0 22,16V6C22,4.89 21.1,4 20,4H4C2.89,4 2,4.89 2,6V16A2,2 0 0,0 4,18H0V20H24V18H20Z"/>
                  </svg>
                </div>
                <h4 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-green-700 transition-colors duration-300">
                  Adaptive Layout
                </h4>
                <p className="text-gray-600 text-sm leading-relaxed">
                  Seamlessly adapts from mobile portrait to tablet landscape to desktop, optimizing content for every screen size.
                </p>
              </div>
              
              {/* Responsive demo */}
              <div className="bg-gray-50 rounded-xl p-4">
                <div className="flex items-center justify-between mb-3">
                  <span className="text-xs font-medium text-gray-700">Layout Demo</span>
                  <div className="flex space-x-1">
                    <div className="w-2 h-2 bg-blue-400 rounded-full"></div>
                    <div className="w-2 h-2 bg-green-400 rounded-full"></div>
                    <div className="w-2 h-2 bg-orange-400 rounded-full"></div>
                  </div>
                </div>
                <div className="space-y-2">
                  <div className="grid grid-cols-1 gap-1">
                    <div className="bg-blue-200 h-4 rounded"></div>
                    <div className="bg-green-200 h-4 rounded"></div>
                  </div>
                  <div className="grid grid-cols-2 gap-1">
                    <div className="bg-orange-200 h-3 rounded"></div>
                    <div className="bg-purple-200 h-3 rounded"></div>
                  </div>
                  <div className="grid grid-cols-3 gap-1">
                    <div className="bg-pink-200 h-2 rounded"></div>
                    <div className="bg-yellow-200 h-2 rounded"></div>
                    <div className="bg-indigo-200 h-2 rounded"></div>
                  </div>
                </div>
              </div>
            </div>

            {/* Offline Capability */}
            <div className="group bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl transition-all duration-500 hover:scale-105 hover:-translate-y-2 md:col-span-2 lg:col-span-1">
              <div className="text-center mb-6">
                <div className="w-16 h-16 bg-gradient-to-br from-orange-100 to-orange-200 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform duration-300">
                  <svg className="w-8 h-8 text-orange-600" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,4A8,8 0 0,1 20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4M12,6A6,6 0 0,0 6,12A6,6 0 0,0 12,18A6,6 0 0,0 18,12A6,6 0 0,0 12,6M12,8A4,4 0 0,1 16,12A4,4 0 0,1 12,16A4,4 0 0,1 8,12A4,4 0 0,1 12,8Z"/>
                  </svg>
                </div>
                <h4 className="text-lg font-bold text-gray-900 mb-2 group-hover:text-orange-700 transition-colors duration-300">
                  Works Offline
                </h4>
                <p className="text-gray-600 text-sm leading-relaxed">
                  No internet? No problem. Add entries, view stats, and manage data even in areas with poor cell coverage.
                </p>
              </div>
              
              {/* Offline demo */}
              <div className="bg-gray-50 rounded-xl p-4">
                <div className="flex items-center justify-between mb-3">
                  <span className="text-xs font-medium text-gray-700">Connection Status</span>
                  <div className="flex items-center space-x-2">
                    <div className="w-2 h-2 bg-red-400 rounded-full"></div>
                    <span className="text-xs text-gray-600">Offline</span>
                  </div>
                </div>
                <div className="space-y-2">
                  <div className="flex items-center justify-between p-2 bg-green-100 border border-green-200 rounded-lg">
                    <span className="text-xs text-green-800">✓ Entry saved locally</span>
                    <span className="text-xs text-green-600">Sync pending</span>
                  </div>
                  <div className="text-center">
                    <span className="text-xs text-gray-500">All features available offline</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Device Comparison Showcase */}
          <div className="bg-gradient-to-br from-gray-50 to-blue-50 rounded-3xl p-8 lg:p-12">
            <div className="text-center mb-12">
              <h4 className="text-xl font-bold text-gray-900 mb-4">
                Same powerful features, optimized for every screen
              </h4>
              <p className="text-gray-600 max-w-2xl mx-auto">
                Experience consistent functionality whether you're quickly logging a fill-up on your phone 
                or analyzing detailed reports on your desktop.
              </p>
            </div>

          <div className="flex flex-col lg:flex-row items-center justify-center space-y-12 lg:space-y-0 lg:space-x-16">
            {/* Mobile View */}
            <div className="group/mobile relative cursor-pointer">
              <div className="absolute -inset-4 bg-gradient-to-r from-blue-600/30 to-orange-500/30 rounded-3xl blur-xl opacity-0 group-hover/mobile:opacity-100 transition-opacity duration-500"></div>
              <div className="relative bg-gray-900 rounded-3xl p-2 shadow-2xl transform transition-all duration-500 group-hover/mobile:scale-110 group-hover/mobile:-rotate-2">
                <div className="bg-white rounded-2xl p-4 w-64 relative overflow-hidden">
                  {/* Animated background */}
                  <div className="absolute inset-0 bg-gradient-to-br from-blue-50/50 to-orange-50/50 opacity-0 group-hover/mobile:opacity-100 transition-opacity duration-500"></div>
                  
                  {/* Mobile Header */}
                  <div className="relative z-10 flex items-center justify-between mb-4">
                    <div className="flex items-center space-x-2">
                      <div className="w-6 h-6 bg-blue-600 rounded-full animate-pulse group-hover/mobile:animate-spin"></div>
                      <span className="font-semibold text-gray-900 text-sm transition-colors duration-300 group-hover/mobile:text-blue-700">Fuel Tracker</span>
                    </div>
                    <div className="w-6 h-6 bg-gray-200 rounded-full transition-colors duration-300 group-hover/mobile:bg-green-400"></div>
                  </div>
                  
                  {/* Mobile Dashboard */}
                  <div className="relative z-10 space-y-3">
                    <div className="bg-blue-50 rounded-lg p-3 transform transition-all duration-300 group-hover/mobile:bg-blue-100 group-hover/mobile:scale-105">
                      <p className="text-xs text-gray-600">This Month</p>
                      <p className="text-lg font-bold text-gray-900 transition-colors duration-300 group-hover/mobile:text-blue-700">$127.50</p>
                      <p className="text-xs text-green-600 flex items-center">
                        <svg className="w-3 h-3 mr-1 animate-bounce" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 10.293a1 1 0 010 1.414l-6 6a1 1 0 01-1.414 0l-6-6a1 1 0 111.414-1.414L9 14.586V3a1 1 0 012 0v11.586l4.293-4.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                        $47 saved
                      </p>
                    </div>
                    
                    <div className="grid grid-cols-2 gap-2">
                      <div className="bg-gray-50 rounded-lg p-2 transform transition-all duration-300 group-hover/mobile:bg-green-50 group-hover/mobile:scale-105">
                        <p className="text-xs text-gray-600">Efficiency</p>
                        <p className="text-sm font-bold transition-colors duration-300 group-hover/mobile:text-green-700">7.2L/100km</p>
                      </div>
                      <div className="bg-gray-50 rounded-lg p-2 transform transition-all duration-300 group-hover/mobile:bg-orange-50 group-hover/mobile:scale-105">
                        <p className="text-xs text-gray-600">Cost/km</p>
                        <p className="text-sm font-bold transition-colors duration-300 group-hover/mobile:text-orange-700">$0.08</p>
                      </div>
                    </div>
                    
                    <button className="w-full bg-blue-600 text-white py-2 rounded-lg text-sm font-medium transform transition-all duration-300 hover:bg-blue-700 hover:scale-105 group-hover/mobile:shadow-lg">
                      Add Fill-up
                    </button>
                  </div>
                </div>
              </div>
              <p className="text-center text-sm text-gray-600 mt-4 transition-colors duration-300 group-hover/mobile:text-blue-600 font-medium">
                📱 Mobile Interface
              </p>
            </div>

            {/* Desktop View */}
            <div className="group/desktop relative cursor-pointer">
              <div className="absolute -inset-4 bg-gradient-to-r from-blue-600/30 to-orange-500/30 rounded-3xl blur-xl opacity-0 group-hover/desktop:opacity-100 transition-opacity duration-500"></div>
              <div className="relative bg-gray-900 rounded-2xl p-3 shadow-2xl transform transition-all duration-500 group-hover/desktop:scale-110 group-hover/desktop:rotate-1">
                <div className="bg-white rounded-xl p-6 w-96 relative overflow-hidden">
                  {/* Animated background */}
                  <div className="absolute inset-0 bg-gradient-to-br from-blue-50/50 to-orange-50/50 opacity-0 group-hover/desktop:opacity-100 transition-opacity duration-500"></div>
                  
                  {/* Desktop Header */}
                  <div className="relative z-10 flex items-center justify-between mb-6">
                    <h3 className="text-xl font-bold text-gray-900 transition-colors duration-300 group-hover/desktop:text-blue-700">Dashboard</h3>
                    <div className="flex space-x-2">
                      <div className="w-3 h-3 bg-red-400 rounded-full transition-all duration-300 group-hover/desktop:animate-pulse"></div>
                      <div className="w-3 h-3 bg-yellow-400 rounded-full transition-all duration-300 group-hover/desktop:animate-pulse" style={{animationDelay: '0.1s'}}></div>
                      <div className="w-3 h-3 bg-green-400 rounded-full transition-all duration-300 group-hover/desktop:animate-pulse" style={{animationDelay: '0.2s'}}></div>
                    </div>
                  </div>
                  
                  {/* Desktop Dashboard */}
                  <div className="relative z-10 grid grid-cols-3 gap-4 mb-6">
                    <div className="bg-blue-50 rounded-lg p-3 text-center transform transition-all duration-300 group-hover/desktop:bg-blue-100 group-hover/desktop:scale-105">
                      <p className="text-xs text-gray-600">Monthly</p>
                      <p className="text-lg font-bold text-gray-900 transition-colors duration-300 group-hover/desktop:text-blue-700">$127.50</p>
                    </div>
                    <div className="bg-green-50 rounded-lg p-3 text-center transform transition-all duration-300 group-hover/desktop:bg-green-100 group-hover/desktop:scale-105">
                      <p className="text-xs text-gray-600">Efficiency</p>
                      <p className="text-lg font-bold text-gray-900 transition-colors duration-300 group-hover/desktop:text-green-700">7.2L</p>
                    </div>
                    <div className="bg-orange-50 rounded-lg p-3 text-center transform transition-all duration-300 group-hover/desktop:bg-orange-100 group-hover/desktop:scale-105">
                      <p className="text-xs text-gray-600">Saved</p>
                      <p className="text-lg font-bold text-gray-900 transition-colors duration-300 group-hover/desktop:text-orange-700">$47</p>
                    </div>
                  </div>
                  
                  {/* Enhanced Chart placeholder */}
                  <div className="relative z-10 bg-gray-50 rounded-lg p-4 mb-4 group-hover/desktop:bg-gray-100 transition-colors duration-300">
                    <div className="flex items-end space-x-1 h-16">
                      <div className="bg-blue-300 w-4 h-8 rounded-t transform transition-all duration-500 group-hover/desktop:h-10 group-hover/desktop:bg-blue-400"></div>
                      <div className="bg-blue-400 w-4 h-12 rounded-t transform transition-all duration-500 group-hover/desktop:h-14 group-hover/desktop:bg-blue-500"></div>
                      <div className="bg-blue-500 w-4 h-10 rounded-t transform transition-all duration-500 group-hover/desktop:h-12 group-hover/desktop:bg-blue-600"></div>
                      <div className="bg-green-500 w-4 h-16 rounded-t transform transition-all duration-500 group-hover/desktop:h-16 group-hover/desktop:bg-green-600"></div>
                      <div className="bg-green-600 w-4 h-14 rounded-t transform transition-all duration-500 group-hover/desktop:h-16 group-hover/desktop:bg-green-700"></div>
                    </div>
                    <div className="flex justify-between text-xs text-gray-500 mt-2">
                      <span>Jan</span>
                      <span>Feb</span>
                      <span>Mar</span>
                      <span>Apr</span>
                      <span>May</span>
                    </div>
                  </div>
                  
                  <div className="relative z-10 flex space-x-2">
                    <button className="flex-1 bg-blue-600 text-white py-2 rounded-lg text-sm font-medium transform transition-all duration-300 hover:bg-blue-700 hover:scale-105 group-hover/desktop:shadow-lg">
                      Add Entry
                    </button>
                    <button className="flex-1 border border-gray-300 text-gray-700 py-2 rounded-lg text-sm font-medium transform transition-all duration-300 hover:bg-gray-50 hover:scale-105 group-hover/desktop:border-blue-300 group-hover/desktop:text-blue-700">
                      View Stats
                    </button>
                  </div>
                </div>
              </div>
              <p className="text-center text-sm text-gray-600 mt-4 transition-colors duration-300 group-hover/desktop:text-blue-600 font-medium">
                💻 Desktop Interface
              </p>
            </div>
          </div>

          {/* Mobile-Specific Features Highlight */}
          <div className="mt-16 bg-gradient-to-r from-blue-600 to-orange-500 rounded-3xl p-8 lg:p-12 text-white">
            <div className="text-center mb-12">
              <h4 className="text-2xl lg:text-3xl font-bold mb-4">
                Built for life on the go
              </h4>
              <p className="text-blue-100 text-lg max-w-3xl mx-auto leading-relaxed">
                Every interaction is designed with mobile users in mind. Quick entries, 
                gesture navigation, and smart defaults make fuel tracking effortless.
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              {/* Quick Entry */}
              <div className="text-center group">
                <div className="w-16 h-16 bg-white/20 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:bg-white/30 group-hover:scale-110 transition-all duration-300">
                  <svg className="w-8 h-8 text-white" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M19,13H13V19H11V13H5V11H11V5H13V11H19V13Z"/>
                  </svg>
                </div>
                <h5 className="font-bold text-lg mb-2">30-Second Entry</h5>
                <p className="text-blue-100 text-sm">Log a fill-up in under 30 seconds with smart suggestions</p>
              </div>

              {/* Gesture Navigation */}
              <div className="text-center group">
                <div className="w-16 h-16 bg-white/20 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:bg-white/30 group-hover:scale-110 transition-all duration-300">
                  <svg className="w-8 h-8 text-white" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M13,20H11V8L5.5,13.5L4.08,12.08L12,4.16L19.92,12.08L18.5,13.5L13,8V20Z"/>
                  </svg>
                </div>
                <h5 className="font-bold text-lg mb-2">Swipe & Tap</h5>
                <p className="text-blue-100 text-sm">Intuitive gestures for quick navigation and data entry</p>
              </div>

              {/* Offline Mode */}
              <div className="text-center group">
                <div className="w-16 h-16 bg-white/20 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:bg-white/30 group-hover:scale-110 transition-all duration-300">
                  <svg className="w-8 h-8 text-white" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12,2A10,10 0 0,0 2,12A10,10 0 0,0 12,22A10,10 0 0,0 22,12A10,10 0 0,0 12,2M12,4A8,8 0 0,1 20,12A8,8 0 0,1 12,20A8,8 0 0,1 4,12A8,8 0 0,1 12,4M12,6A6,6 0 0,0 6,12A6,6 0 0,0 12,18A6,6 0 0,0 18,12A6,6 0 0,0 12,6M12,8A4,4 0 0,1 16,12A4,4 0 0,1 12,16A4,4 0 0,1 8,12A4,4 0 0,1 12,8Z"/>
                  </svg>
                </div>
                <h5 className="font-bold text-lg mb-2">Always Available</h5>
                <p className="text-blue-100 text-sm">Works perfectly even without internet connection</p>
              </div>

              {/* Smart Suggestions */}
              <div className="text-center group">
                <div className="w-16 h-16 bg-white/20 rounded-2xl flex items-center justify-center mx-auto mb-4 group-hover:bg-white/30 group-hover:scale-110 transition-all duration-300">
                  <svg className="w-8 h-8 text-white" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12,2C13.1,2 14,2.9 14,4C14,5.1 13.1,6 12,6C10.9,6 10,5.1 10,4C10,2.9 10.9,2 12,2M21,9V7L15,1L13.5,2.5L16.17,5.17L10.58,10.76C10.22,10.54 9.81,10.4 9.37,10.4C7.95,10.4 6.8,11.5 6.8,12.9C6.8,14.3 7.95,15.4 9.37,15.4C10.78,15.4 11.93,14.3 11.93,12.9C11.93,12.46 11.79,12.05 11.57,11.69L17.24,6H19.5L21,9M4,9V7H1V21H15V19H4V9Z"/>
                  </svg>
                </div>
                <h5 className="font-bold text-lg mb-2">AI Assistance</h5>
                <p className="text-blue-100 text-sm">Smart predictions based on your driving patterns</p>
              </div>
            </div>

            {/* Call to Action */}
            <div className="text-center mt-12">
              <p className="text-xl font-semibold mb-6">
                Ready to experience mobile fuel tracking done right?
              </p>
              <button className="bg-white text-blue-600 px-8 py-4 rounded-xl font-bold text-lg hover:bg-blue-50 hover:scale-105 transform transition-all duration-300 shadow-lg hover:shadow-xl">
                Try it on your phone →
              </button>
            </div>
          </div>
          </div>
        </div>
      </div>
    </section>
  );
}