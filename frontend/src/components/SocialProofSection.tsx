/**
 * Social proof section with user persona scenarios and testimonials
 */
import { useScrollAnimation, useStaggeredAnimation } from '../hooks/useScrollAnimation';

interface UserScenario {
  id: string;
  persona: string;
  avatar: string;
  challenge: string;
  solution: string;
  result: string;
  savings: string;
  timeframe: string;
  quote: string;
  name: string;
  location: string;
}

interface Testimonial {
  id: string;
  name: string;
  role: string;
  avatar: string;
  quote: string;
  metric: string;
  value: string;
  timeframe: string;
}

interface AppStatistic {
  metric: string;
  value: string;
  context: string;
  icon: string;
}

const userScenarios: UserScenario[] = [
  {
    id: 'commuter',
    persona: 'Daily Commuter',
    avatar: '👨‍💼',
    challenge: 'Spending too much on gas for my 45-minute daily commute without knowing where my money was going',
    solution: 'Started tracking every fill-up and discovered I was using premium gas unnecessarily and found cheaper stations',
    result: 'Reduced monthly fuel costs by 23% and improved route efficiency',
    savings: '$67',
    timeframe: 'per month',
    quote: "I had no idea I was wasting so much money on premium gas. This app helped me optimize my commute and save real money.",
    name: 'Michael Chen',
    location: 'Toronto, ON'
  },
  {
    id: 'road-tripper',
    persona: 'Road Trip Enthusiast',
    avatar: '🏕️',
    challenge: 'Planning road trips without knowing actual fuel costs and efficiency across different terrains',
    solution: 'Used historical data to plan routes and budget accurately for weekend adventures',
    result: 'Better trip planning and 18% improvement in fuel efficiency awareness',
    savings: '$340',
    timeframe: 'on last road trip',
    quote: "Now I can plan road trips with confidence, knowing exactly how much fuel will cost and which routes are most efficient.",
    name: 'Sarah Johnson',
    location: 'Calgary, AB'
  },
  {
    id: 'budget-conscious',
    persona: 'Budget-Conscious Driver',
    avatar: '💡',
    challenge: 'Trying to reduce household expenses but not sure how much I actually spend on fuel',
    solution: 'Tracked all fuel expenses and identified patterns in spending and efficiency',
    result: 'Cut fuel budget by 15% through better driving habits and station choices',
    savings: '$43',
    timeframe: 'per month',
    quote: "Seeing my actual fuel spending patterns was eye-opening. Small changes in my driving habits made a big difference.",
    name: 'David Rodriguez',
    location: 'Vancouver, BC'
  }
];

const testimonials: Testimonial[] = [
  {
    id: 'fleet-manager',
    name: 'Jennifer Walsh',
    role: 'Small Business Owner',
    avatar: '👩‍💼',
    quote: "Managing fuel costs for my delivery business was a nightmare until I found this tracker. The detailed analytics helped me optimize routes and reduce costs by 28%.",
    metric: 'Business savings',
    value: '$1,240',
    timeframe: 'in 6 months'
  },
  {
    id: 'family-driver',
    name: 'Robert Kim',
    role: 'Family Driver',
    avatar: '👨‍👩‍👧‍👦',
    quote: "With two teenagers learning to drive, tracking our family's fuel usage became essential. We've saved enough to cover their driving lessons!",
    metric: 'Family savings',
    value: '$156',
    timeframe: 'per month'
  },
  {
    id: 'eco-conscious',
    name: 'Emma Thompson',
    role: 'Environmental Advocate',
    avatar: '🌱',
    quote: "Beyond saving money, this app helped me reduce my carbon footprint by 22% through better driving habits and route optimization.",
    metric: 'Efficiency gain',
    value: '22%',
    timeframe: 'improvement'
  }
];

const appStatistics: AppStatistic[] = [
  {
    metric: 'Average Monthly Savings',
    value: '$52',
    context: 'per vehicle tracked',
    icon: '💰'
  },
  {
    metric: 'Efficiency Improvement',
    value: '16%',
    context: 'after 3 months of tracking',
    icon: '📈'
  },
  {
    metric: 'Cost Awareness',
    value: '89%',
    context: 'of users report better spending awareness',
    icon: '🎯'
  }
];

export default function SocialProofSection() {
  const { elementRef: headerRef, isVisible: headerVisible } = useScrollAnimation({ threshold: 0.2 });
  const { containerRef: statsRef, visibleItems: visibleStats } = useStaggeredAnimation(3, 100);
  const { containerRef: scenariosRef, visibleItems: visibleScenarios } = useStaggeredAnimation(3, 150);

  return (
    <section className="py-12 sm:py-16 lg:py-20 bg-gradient-to-br from-green-50 to-blue-50" aria-labelledby="social-proof-heading">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div 
          ref={headerRef}
          className={`text-center mb-8 sm:mb-12 animate-fade-in ${headerVisible ? 'visible' : ''}`}
        >
          <h2 id="social-proof-heading" className="text-2xl xs:text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 mb-4">
            Join Drivers Saving Money Every Month
          </h2>
          <p className="text-base sm:text-lg lg:text-xl text-gray-600 max-w-3xl mx-auto leading-relaxed px-4">
            Real drivers, real results. See how fuel tracking transforms spending habits and driving efficiency.
          </p>
        </div>

        {/* Statistics Grid */}
        <div 
          ref={statsRef}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-6 mb-8 sm:mb-12 lg:mb-16"
        >
          {appStatistics.map((stat, index) => (
            <div 
              key={index} 
              className={`group bg-white rounded-lg shadow-md p-4 sm:p-6 text-center hover:shadow-2xl hover:scale-110 hover:-translate-y-3 transition-all duration-500 cursor-pointer animate-scale-in ${visibleStats.has(index) ? 'visible' : ''}`}
            >
              <div className="text-3xl sm:text-4xl mb-2 sm:mb-3 group-hover:scale-125 group-hover:rotate-12 transition-transform duration-300" aria-hidden="true">{stat.icon}</div>
              <div className="text-2xl sm:text-3xl font-bold text-blue-600 mb-1 sm:mb-2 group-hover:text-blue-700 group-hover:scale-110 transition-all duration-300">{stat.value}</div>
              <div className="text-base sm:text-lg font-semibold text-gray-900 mb-1 group-hover:text-gray-800 transition-colors duration-300">{stat.metric}</div>
              <div className="text-xs sm:text-sm text-gray-600 group-hover:text-gray-700 transition-colors duration-300">{stat.context}</div>
            </div>
          ))}
        </div>

        {/* User Scenarios */}
        <div 
          ref={scenariosRef}
          className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8 mb-8 sm:mb-12 lg:mb-16"
        >
          {userScenarios.map((scenario) => (
            <div 
              key={scenario.id} 
              className={`group bg-white rounded-lg shadow-lg p-4 sm:p-6 hover:shadow-2xl hover:scale-105 hover:-translate-y-2 transition-all duration-500 cursor-pointer animate-fade-in ${visibleScenarios.has(userScenarios.indexOf(scenario)) ? 'visible' : ''}`}
            >
              {/* Persona Header */}
              <div className="flex items-center mb-4">
                <div className="text-3xl mr-3 group-hover:scale-110 group-hover:rotate-6 transition-transform duration-300" aria-hidden="true">{scenario.avatar}</div>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900 group-hover:text-blue-700 transition-colors duration-300">{scenario.persona}</h3>
                  <div className="flex items-center text-sm text-green-600 font-medium group-hover:text-green-700 transition-colors duration-300">
                    <span className="mr-1 group-hover:scale-110 transition-transform duration-300">💰</span>
                    Saved {scenario.savings} {scenario.timeframe}
                  </div>
                </div>
              </div>

              {/* Challenge */}
              <div className="mb-4">
                <h4 className="text-sm font-semibold text-red-600 mb-2 uppercase tracking-wide">Challenge</h4>
                <p className="text-gray-700 text-sm leading-relaxed">{scenario.challenge}</p>
              </div>

              {/* Solution */}
              <div className="mb-4">
                <h4 className="text-sm font-semibold text-blue-600 mb-2 uppercase tracking-wide">Solution</h4>
                <p className="text-gray-700 text-sm leading-relaxed">{scenario.solution}</p>
              </div>

              {/* Result */}
              <div className="mb-4">
                <h4 className="text-sm font-semibold text-green-600 mb-2 uppercase tracking-wide">Result</h4>
                <p className="text-gray-700 text-sm leading-relaxed font-medium">{scenario.result}</p>
              </div>

              {/* Quote and Attribution */}
              <blockquote className="border-l-4 border-blue-500 pl-4 mb-3">
                <p className="italic text-gray-600 text-sm leading-relaxed mb-2">
                  "{scenario.quote}"
                </p>
                <cite className="text-xs text-gray-500 font-medium not-italic">
                  — {scenario.name}, {scenario.location}
                </cite>
              </blockquote>
            </div>
          ))}
        </div>

        {/* Testimonials Section */}
        <div className="mb-16">
          <h3 className="text-2xl font-bold text-gray-900 text-center mb-8">
            What Our Users Are Saying
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {testimonials.map((testimonial) => (
              <div key={testimonial.id} className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow border-t-4 border-blue-500">
                {/* Testimonial Header */}
                <div className="flex items-center mb-4">
                  <div className="text-2xl mr-3" aria-hidden="true">{testimonial.avatar}</div>
                  <div>
                    <h4 className="font-semibold text-gray-900">{testimonial.name}</h4>
                    <p className="text-sm text-gray-600">{testimonial.role}</p>
                  </div>
                </div>

                {/* Quote */}
                <blockquote className="text-gray-700 text-sm leading-relaxed mb-4 italic">
                  "{testimonial.quote}"
                </blockquote>

                {/* Metric */}
                <div className="bg-green-50 rounded-lg p-3 text-center">
                  <div className="text-lg font-bold text-green-600">{testimonial.value}</div>
                  <div className="text-xs text-green-700 font-medium">{testimonial.metric}</div>
                  <div className="text-xs text-gray-600">{testimonial.timeframe}</div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Success Stories Highlight */}
        <div className="bg-gradient-to-r from-blue-600 to-blue-700 rounded-lg p-8 text-white mb-16">
          <div className="text-center">
            <h3 className="text-2xl font-bold mb-4">Real Results from Real Drivers</h3>
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
              <div className="text-center">
                <div className="text-3xl font-bold mb-1">$847</div>
                <div className="text-sm opacity-90">Average annual savings</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold mb-1">19%</div>
                <div className="text-sm opacity-90">Average efficiency improvement</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold mb-1">3.2</div>
                <div className="text-sm opacity-90">Months to see significant savings</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold mb-1">94%</div>
                <div className="text-sm opacity-90">Users continue tracking after 6 months</div>
              </div>
            </div>
          </div>
        </div>

        {/* Call to Action */}
        <div className="text-center mt-12">
          <p className="text-lg text-gray-700 mb-6">
            Ready to start saving money on fuel like these drivers?
          </p>
          <button 
            onClick={() => {
              const authSection = document.getElementById('auth-section');
              if (authSection) {
                authSection.scrollIntoView({ behavior: 'smooth' });
              }
            }}
            className="group relative bg-orange-500 hover:bg-orange-600 text-white font-semibold px-8 py-3 rounded-lg text-lg transition-all duration-300 shadow-lg hover:shadow-2xl hover:scale-110 hover:-translate-y-1 overflow-hidden"
          >
            {/* Shine effect */}
            <div className="absolute inset-0 bg-gradient-to-r from-transparent via-white/20 to-transparent -skew-x-12 -translate-x-full group-hover:translate-x-full transition-transform duration-700"></div>
            
            <span className="relative z-10">Start Tracking Your Fuel Today</span>
          </button>
        </div>
      </div>
    </section>
  );
}