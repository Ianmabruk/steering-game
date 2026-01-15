import forms from '@tailwindcss/forms'

export default {
  content: [
    "./index.html",
    "./components/**/*.{js,jsx}",
    "./App.jsx",
    "./main.jsx",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#0f172a',
        secondary: '#1e293b',
        accent: '#0ea5e9',
        success: '#10b981',
        danger: '#ef4444',
        warning: '#f59e0b',
      },
      boxShadow: {
        'glow': '0 0 20px rgba(14, 165, 233, 0.5)',
        'glow-lg': '0 0 40px rgba(14, 165, 233, 0.8)',
      },
    },
  },
  plugins: [
    forms,
  ],
}
