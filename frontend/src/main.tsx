// Safari-specific module loading fix
if (typeof window !== 'undefined') {
  // Fix Safari's module loading issues
  if (!window.Promise) {
    window.Promise = Promise
  }
  
  // Fix Safari's global issues
  if (typeof global === 'undefined') {
    (window as { global?: typeof window }).global = window
  }
  
  // Fix Safari's fetch issues
  if (!window.fetch) {
    window.fetch = function(url: string, options?: RequestInit) {
      return new Promise((resolve, reject) => {
        const xhr = new XMLHttpRequest()
        xhr.open(options?.method || 'GET', url)
        if (options?.headers) {
          Object.keys(options.headers).forEach(key => {
            xhr.setRequestHeader(key, options.headers[key])
          })
        }
        xhr.onload = () => resolve({
          ok: xhr.status >= 200 && xhr.status < 300,
          status: xhr.status,
          json: () => Promise.resolve(JSON.parse(xhr.responseText)),
          text: () => Promise.resolve(xhr.responseText)
        } as Response)
        xhr.onerror = () => reject(new Error('Network error'))
        xhr.send(options?.body)
      })
    }
  }
}

// Import React and other modules after Safari fixes
import ReactDOM from 'react-dom/client'
import App from './App'
import './styles/tailwind.css'

// Safari-specific error handling
window.addEventListener('error', (event) => {
  console.error('Safari error:', event.error)
  // Show error message instead of blank screen
  if (event.error) {
    const root = document.getElementById('root')
    if (root) {
      root.innerHTML = `
        <div style="padding: 20px; font-family: Arial, sans-serif; text-align: center;">
          <h1>Loading Error</h1>
          <p>Error: ${event.error.message}</p>
          <p>Please refresh the page or try a different browser.</p>
          <button onclick="window.location.reload()" style="padding: 10px 20px; margin-top: 10px;">Reload Page</button>
        </div>
      `
    }
  }
})

// Safari-specific unhandled promise rejection handling
window.addEventListener('unhandledrejection', (event) => {
  console.error('Safari promise rejection:', event.reason)
  event.preventDefault()
})

// Try to render the app with error handling
try {
  const rootElement = document.getElementById('root')
  if (rootElement) {
    const root = ReactDOM.createRoot(rootElement)
    // Remove StrictMode for Safari compatibility
    root.render(<App />)
  } else {
    console.error('Root element not found')
    document.body.innerHTML = '<div style="padding: 20px; font-family: Arial, sans-serif;"><h1>Loading Error</h1><p>Root element not found.</p></div>'
  }
} catch (error) {
  console.error('React rendering error:', error)
  document.body.innerHTML = `
    <div style="padding: 20px; font-family: Arial, sans-serif; text-align: center;">
      <h1>Loading Error</h1>
      <p>Error: ${error}</p>
      <p>Please refresh the page or try a different browser.</p>
      <button onclick="window.location.reload()" style="padding: 10px 20px; margin-top: 10px;">Reload Page</button>
    </div>
  `
}
