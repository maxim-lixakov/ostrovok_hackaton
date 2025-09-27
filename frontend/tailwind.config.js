/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        // Custom color scheme
        brand: {
          DEFAULT: 'rgb(172, 239, 129)', // Light green background
          dark: 'rgb(140, 200, 100)',     // Darker green
          light: 'rgb(200, 255, 160)',    // Lighter green
        },
        // Also define as direct colors for better compatibility
        'ostrovok-green': 'rgb(172, 239, 129)',
        'ostrovok-green-dark': 'rgb(140, 200, 100)',
        'ostrovok-green-light': 'rgb(200, 255, 160)',
        'ostrovok-blue': 'rgb(25, 72, 196)',
        primary: {
          50: '#E0F7FA',
          100: '#B2EBF2',
          200: '#80DEEA',
          300: '#4DD0E1',
          400: '#26C6DA',
          500: '#00BCD4',
          600: '#00ACC1',
          700: '#0097A7',
          800: '#00838F',
          900: '#006064',
        },
        secondary: {
          50: '#E3F2FD',
          100: '#BBDEFB',
          200: '#90CAF9',
          300: '#64B5F6',
          400: '#42A5F5',
          500: '#2196F3',
          600: '#1E88E5',
          700: '#1976D2',
          800: '#1565C0',
          900: '#0D47A1',
        },
        surface: '#F8FAFB',
        background: '#FFFFFF',
        text: {
          primary: 'rgb(25, 72, 196)', // Blue font color
          secondary: 'rgb(60, 100, 200)', // Lighter blue
          muted: 'rgb(100, 130, 220)', // Even lighter blue
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'Helvetica Neue', 'Arial', 'sans-serif'],
        display: ['Inter', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        xl2: '1rem',
        '2xl': '1.5rem',
        '3xl': '2rem',
      },
      boxShadow: {
        'ostrovok': '0 4px 20px rgba(172, 239, 129, 0.2)',
        'ostrovok-lg': '0 8px 30px rgba(172, 239, 129, 0.3)',
      },
      spacing: {
        '18': '4.5rem',
        '88': '22rem',
      }
    },
  },
  plugins: [],
}
