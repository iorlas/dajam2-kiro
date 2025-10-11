import React, { useState, useMemo } from 'react'
import { BrandStatistic } from '../api/statistics'

interface BrandComparisonTableProps {
  data: BrandStatistic[]
  unitSystem: 'metric' | 'imperial'
}

type SortField = keyof BrandStatistic
type SortDirection = 'asc' | 'desc'

interface SortConfig {
  field: SortField
  direction: SortDirection
}

export default function BrandComparisonTable({ data, unitSystem }: BrandComparisonTableProps) {
  const [sortConfig, setSortConfig] = useState<SortConfig>({ field: 'fuel_brand', direction: 'asc' })
  const [filterText, setFilterText] = useState('')

  // Filter and sort data
  const processedData = useMemo(() => {
    let filtered = data

    // Apply text filter
    if (filterText) {
      const searchTerm = filterText.toLowerCase()
      filtered = data.filter(item => 
        item.fuel_brand.toLowerCase().includes(searchTerm) ||
        item.fuel_grade.toLowerCase().includes(searchTerm)
      )
    }

    // Apply sorting
    const sorted = [...filtered].sort((a, b) => {
      const aValue = a[sortConfig.field]
      const bValue = b[sortConfig.field]

      // Handle null/undefined values
      if (aValue == null && bValue == null) return 0
      if (aValue == null) return sortConfig.direction === 'asc' ? 1 : -1
      if (bValue == null) return sortConfig.direction === 'asc' ? -1 : 1

      // Handle numeric values (extract from formatted strings)
      if (typeof aValue === 'string' && typeof bValue === 'string') {
        const aNum = parseFloat(aValue.replace(/[^0-9.-]/g, ''))
        const bNum = parseFloat(bValue.replace(/[^0-9.-]/g, ''))
        
        if (!isNaN(aNum) && !isNaN(bNum)) {
          return sortConfig.direction === 'asc' ? aNum - bNum : bNum - aNum
        }
      }

      // Handle string comparison
      if (typeof aValue === 'string' && typeof bValue === 'string') {
        return sortConfig.direction === 'asc' 
          ? aValue.localeCompare(bValue)
          : bValue.localeCompare(aValue)
      }

      // Handle numeric comparison
      if (typeof aValue === 'number' && typeof bValue === 'number') {
        return sortConfig.direction === 'asc' ? aValue - bValue : bValue - aValue
      }

      return 0
    })

    return sorted
  }, [data, sortConfig, filterText])

  const handleSort = (field: SortField) => {
    setSortConfig(prev => ({
      field,
      direction: prev.field === field && prev.direction === 'asc' ? 'desc' : 'asc'
    }))
  }

  const getSortIcon = (field: SortField) => {
    if (sortConfig.field !== field) {
      return <span className="text-gray-400">↕</span>
    }
    return sortConfig.direction === 'asc' ? 
      <span className="text-blue-600">↑</span> : 
      <span className="text-blue-600">↓</span>
  }

  const columns = [
    { key: 'fuel_brand' as SortField, label: 'Brand', sortable: true },
    { key: 'fuel_grade' as SortField, label: 'Grade', sortable: true },
    { key: 'fill_up_count' as SortField, label: 'Fill-ups', sortable: true },
    { 
      key: 'average_cost_per_unit' as SortField, 
      label: unitSystem === 'metric' ? 'Avg Cost/L' : 'Avg Cost/Gal', 
      sortable: true 
    },
    { 
      key: 'average_consumption' as SortField, 
      label: unitSystem === 'metric' ? 'Avg L/100km' : 'Avg MPG', 
      sortable: true 
    },
    { 
      key: 'average_cost_per_distance' as SortField, 
      label: unitSystem === 'metric' ? 'Cost/km' : 'Cost/mi', 
      sortable: true 
    },
    { key: 'total_spend' as SortField, label: 'Total Spend', sortable: true },
    { 
      key: 'total_quantity' as SortField, 
      label: unitSystem === 'metric' ? 'Total Liters' : 'Total Gallons', 
      sortable: true 
    }
  ]

  return (
    <div className="space-y-4">
      {/* Filter input */}
      <div className="flex justify-between items-center">
        <div className="flex-1 max-w-md">
          <input
            type="text"
            placeholder="Filter by brand or grade..."
            value={filterText}
            onChange={(e) => setFilterText(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        <div className="text-sm text-gray-600 ml-4">
          {processedData.length} of {data.length} entries
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              {columns.map((column) => (
                <th
                  key={column.key}
                  className={`px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider ${
                    column.sortable ? 'cursor-pointer hover:bg-gray-100' : ''
                  }`}
                  onClick={column.sortable ? () => handleSort(column.key) : undefined}
                >
                  <div className="flex items-center space-x-1">
                    <span>{column.label}</span>
                    {column.sortable && getSortIcon(column.key)}
                  </div>
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {processedData.map((item, index) => (
              <tr key={`${item.fuel_brand}-${item.fuel_grade}`} className="hover:bg-gray-50">
                <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                  {item.fuel_brand}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.fuel_grade}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.fill_up_count}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.average_cost_per_unit || 'N/A'}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.average_consumption || 'N/A'}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.average_cost_per_distance || 'N/A'}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.total_spend || 'N/A'}
                </td>
                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                  {item.total_quantity || 'N/A'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {processedData.length === 0 && filterText && (
        <div className="text-center py-8">
          <p className="text-gray-500">No results found for "{filterText}"</p>
        </div>
      )}
    </div>
  )
}