import { useEffect } from 'react'

export default function PrivacyPolicy() {
  useEffect(() => {
    document.title = 'Privacy Policy - Fuel Tracker'
  }, [])

  return (
    <div className="max-w-4xl mx-auto py-8">
      <div className="bg-white rounded-lg shadow-sm border p-8">
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            Privacy Policy
          </h1>
          <p className="text-gray-600">
            Last updated: {new Date().toLocaleDateString()}
          </p>
        </header>

        <div className="prose prose-gray max-w-none">
          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              1. Information We Collect
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              Fuel Tracker is designed as a local-first application. All data you enter, including vehicle information, fuel entries, and personal preferences, is stored locally on your device. We do not collect, transmit, or store any personal information on external servers.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              2. How We Use Your Information
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              Your data is used solely to provide the fuel tracking functionality within the application. This includes:
            </p>
            <ul className="list-disc list-inside text-gray-700 space-y-2 mb-4">
              <li>Calculating fuel consumption and efficiency metrics</li>
              <li>Generating reports and statistics about your fuel usage</li>
              <li>Providing vehicle comparison and analysis features</li>
              <li>Maintaining your application preferences and settings</li>
            </ul>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              3. Data Storage and Security
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              All your data is stored locally on your device using secure browser storage mechanisms. We implement appropriate technical measures to protect your data from unauthorized access, alteration, or destruction within the local environment.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              4. Data Sharing and Third Parties
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              We do not share, sell, rent, or trade your personal information with third parties. Since Fuel Tracker operates as a local-first application, your data never leaves your device unless you explicitly choose to export it.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              5. Cookies and Tracking
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              Fuel Tracker uses local storage and session storage to maintain your application state and preferences. We do not use tracking cookies or analytics services that would transmit your data to external parties.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              6. Your Rights and Control
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              You have complete control over your data:
            </p>
            <ul className="list-disc list-inside text-gray-700 space-y-2 mb-4">
              <li>Access: You can view all your data within the application</li>
              <li>Modification: You can edit or update any information you've entered</li>
              <li>Deletion: You can delete individual entries or clear all data</li>
              <li>Export: You can export your data for backup or migration purposes</li>
            </ul>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              7. Data Retention
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              Your data is retained locally on your device for as long as you choose to keep it. You can delete individual entries or all data at any time through the application interface.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              8. Children's Privacy
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              Fuel Tracker is not intended for use by children under the age of 13. We do not knowingly collect personal information from children under 13.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              9. Changes to This Privacy Policy
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              We may update this Privacy Policy from time to time. Any changes will be posted within the application, and the "Last updated" date will be revised accordingly.
            </p>
          </section>

          <section className="mb-8">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              10. Contact Us
            </h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              If you have any questions about this Privacy Policy or our data practices, please contact us through the application's support channels.
            </p>
          </section>
        </div>
      </div>
    </div>
  )
}