import React from 'react'

interface PeriodSelectorProps {
  selectedPeriod: number
  onPeriodChange: (period: number) => void
}

const PERIOD_OPTIONS = [
  { value: 7, label: 'Last 7 days' },
  { value: 30, label: 'Last 30 days' },
  { value: 90, label: 'Last 90 days' },
  { value: 365, label: 'Last year' }
]

export default function PeriodSelector({ selectedPeriod, onPeriodChange }: PeriodSelectorProps) {
  return (
    <div className="min-w-0">
      <label htmlFor="period-selector" className="sr-only">
        Select time period for data
      </label>
      <select
        id="period-selector"
        value={selectedPeriod}
        onChange={(e) => onPeriodChange(Number(e.target.value))}
        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
        aria-label="Select time period to filter data"
      >
        {PERIOD_OPTIONS.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>
    </div>
  )
}