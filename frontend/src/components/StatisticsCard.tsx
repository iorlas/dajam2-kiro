import React from 'react'

interface StatisticsCardProps {
  title: string
  value: string
  subtitle?: string
  icon?: string
  trend?: {
    value: number
    isPositive: boolean
  }
}

export default function StatisticsCard({ 
  title, 
  value, 
  subtitle, 
  icon, 
  trend 
}: StatisticsCardProps) {
  const trendAriaLabel = trend 
    ? `${trend.isPositive ? 'Increased' : 'Decreased'} by ${Math.abs(trend.value)} percent compared to last period`
    : undefined;

  return (
    <div 
      className="bg-white p-4 sm:p-6 rounded-lg shadow hover:shadow-md transition-shadow"
      role="region"
      aria-labelledby={`stat-title-${title.replace(/\s+/g, '-').toLowerCase()}`}
    >
      <div className="flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <p 
            className="text-sm font-medium text-gray-600 mb-1 truncate"
            id={`stat-title-${title.replace(/\s+/g, '-').toLowerCase()}`}
          >
            {title}
          </p>
          <p className="text-xl sm:text-2xl font-bold text-gray-900 mb-1 break-words">
            {value}
          </p>
          {subtitle && (
            <p className="text-sm text-gray-500 truncate">{subtitle}</p>
          )}
          {trend && (
            <div className="flex items-center mt-2">
              <span
                className={`text-sm font-medium ${
                  trend.isPositive ? 'text-green-600' : 'text-red-600'
                }`}
                aria-label={trendAriaLabel}
              >
                <span aria-hidden="true">{trend.isPositive ? '↗' : '↘'}</span> {Math.abs(trend.value)}%
              </span>
              <span className="text-xs text-gray-500 ml-1" aria-hidden="true">vs last period</span>
            </div>
          )}
        </div>
        {icon && (
          <div className="text-2xl sm:text-3xl opacity-80 ml-2 sm:ml-4 flex-shrink-0" aria-hidden="true">
            {icon}
          </div>
        )}
      </div>
    </div>
  )
}