import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './styles/tailwind.css'

// Safari polyfills and compatibility fixes
if (typeof window !== 'undefined') {
  // Fix for Safari's strict mode issues
  if (typeof global === 'undefined') {
    (window as any).global = window
  }
  
  // Safari-specific fixes for fetch
  if (!window.fetch) {
    // Use a simple fetch polyfill for Safari
    window.fetch = function(url: string, options?: any) {
      return new Promise((resolve, reject) => {
        const xhr = new XMLHttpRequest()
        xhr.open(options?.method || 'GET', url)
        xhr.onload = () => resolve({
          ok: xhr.status >= 200 && xhr.status < 300,
          status: xhr.status,
          json: () => Promise.resolve(JSON.parse(xhr.responseText)),
          text: () => Promise.resolve(xhr.responseText)
        } as any)
        xhr.onerror = () => reject(new Error('Network error'))
        xhr.send(options?.body)
      })
    }
  }
}

// Safari-specific error handling
window.addEventListener('error', (event) => {
  console.error('Safari error:', event.error)
  // Prevent blank screen by showing error message
  if (event.error && event.error.message.includes('Safari')) {
    document.body.innerHTML = '<div style="padding: 20px; font-family: Arial, sans-serif;"><h1>Loading Error</h1><p>Please refresh the page or try a different browser.</p></div>'
  }
})

// Safari-specific unhandled promise rejection handling
window.addEventListener('unhandledrejection', (event) => {
  console.error('Safari promise rejection:', event.reason)
  event.preventDefault()
})

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
