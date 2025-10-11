import React from 'react'

interface DataPoint {
  [key: string]: any
}

interface LineChartProps {
  data: DataPoint[]
  xKey: string
  yKey: string
  color?: string
  yAxisLabel?: string
  height?: number
}

export default function LineChart({ 
  data, 
  xKey, 
  yKey, 
  color = '#3B82F6', 
  yAxisLabel,
  height = 256 
}: LineChartProps) {
  if (!data || data.length === 0) {
    return (
      <div 
        className="flex items-center justify-center text-gray-500 border border-gray-200 rounded"
        style={{ height }}
      >
        No data available
      </div>
    )
  }

  // Filter out null/undefined values and sort by date
  const validData = data
    .filter(point => point[yKey] !== null && point[yKey] !== undefined)
    .sort((a, b) => new Date(a[xKey]).getTime() - new Date(b[xKey]).getTime())

  if (validData.length === 0) {
    return (
      <div 
        className="flex items-center justify-center text-gray-500 border border-gray-200 rounded"
        style={{ height }}
      >
        No valid data points
      </div>
    )
  }

  // Calculate dimensions and scales
  const padding = 40
  const chartWidth = 600 - (padding * 2)
  const chartHeight = height - (padding * 2)

  const yValues = validData.map(d => d[yKey])
  const minY = Math.min(...yValues)
  const maxY = Math.max(...yValues)
  const yRange = maxY - minY || 1

  // Create SVG path
  const pathData = validData.map((point, index) => {
    const x = (index / (validData.length - 1)) * chartWidth + padding
    const y = chartHeight - ((point[yKey] - minY) / yRange) * chartHeight + padding
    return `${index === 0 ? 'M' : 'L'} ${x} ${y}`
  }).join(' ')

  // Format date for display
  const formatDate = (dateStr: string) => {
    const date = new Date(dateStr)
    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
  }

  // Format value for display
  const formatValue = (value: number) => {
    return typeof value === 'number' ? value.toFixed(2) : value
  }

  return (
    <div className="w-full">
      <svg width="100%" height={height} viewBox={`0 0 600 ${height}`} className="overflow-visible">
        {/* Grid lines */}
        <defs>
          <pattern id="grid" width="50" height="40" patternUnits="userSpaceOnUse">
            <path d="M 50 0 L 0 0 0 40" fill="none" stroke="#f3f4f6" strokeWidth="1"/>
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#grid)" />
        
        {/* Y-axis */}
        <line 
          x1={padding} 
          y1={padding} 
          x2={padding} 
          y2={height - padding} 
          stroke="#e5e7eb" 
          strokeWidth="2"
        />
        
        {/* X-axis */}
        <line 
          x1={padding} 
          y1={height - padding} 
          x2={600 - padding} 
          y2={height - padding} 
          stroke="#e5e7eb" 
          strokeWidth="2"
        />
        
        {/* Y-axis labels */}
        {[0, 0.25, 0.5, 0.75, 1].map((ratio, index) => {
          const y = chartHeight - (ratio * chartHeight) + padding
          const value = minY + (ratio * yRange)
          return (
            <g key={index}>
              <line 
                x1={padding - 5} 
                y1={y} 
                x2={padding} 
                y2={y} 
                stroke="#9ca3af" 
                strokeWidth="1"
              />
              <text 
                x={padding - 10} 
                y={y + 4} 
                textAnchor="end" 
                className="text-xs fill-gray-600"
              >
                {formatValue(value)}
              </text>
            </g>
          )
        })}
        
        {/* X-axis labels */}
        {validData.map((point, index) => {
          if (index % Math.ceil(validData.length / 5) === 0 || index === validData.length - 1) {
            const x = (index / (validData.length - 1)) * chartWidth + padding
            return (
              <g key={index}>
                <line 
                  x1={x} 
                  y1={height - padding} 
                  x2={x} 
                  y2={height - padding + 5} 
                  stroke="#9ca3af" 
                  strokeWidth="1"
                />
                <text 
                  x={x} 
                  y={height - padding + 18} 
                  textAnchor="middle" 
                  className="text-xs fill-gray-600"
                >
                  {formatDate(point[xKey])}
                </text>
              </g>
            )
          }
          return null
        })}
        
        {/* Data line */}
        <path 
          d={pathData} 
          fill="none" 
          stroke={color} 
          strokeWidth="3" 
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        
        {/* Data points */}
        {validData.map((point, index) => {
          const x = (index / (validData.length - 1)) * chartWidth + padding
          const y = chartHeight - ((point[yKey] - minY) / yRange) * chartHeight + padding
          return (
            <circle 
              key={index}
              cx={x} 
              cy={y} 
              r="4" 
              fill={color}
              className="hover:r-6 transition-all cursor-pointer"
            >
              <title>{`${formatDate(point[xKey])}: ${formatValue(point[yKey])}`}</title>
            </circle>
          )
        })}
        
        {/* Y-axis label */}
        {yAxisLabel && (
          <text 
            x="20" 
            y={height / 2} 
            textAnchor="middle" 
            className="text-sm fill-gray-700"
            transform={`rotate(-90, 20, ${height / 2})`}
          >
            {yAxisLabel}
          </text>
        )}
      </svg>
    </div>
  )
}