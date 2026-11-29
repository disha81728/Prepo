import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
      <Toaster
        position="top-right"
        toastOptions={{
          duration: 3000,
          style: {
            background: '#1c1a28',
            color: '#f7f7f8',
            border: '1px solid rgba(255, 255, 255, 0.12)',
            borderRadius: '10px',
            fontFamily: 'Inter, sans-serif',
            fontSize: '14px',
          },
          success: {
            iconTheme: { primary: '#42946e', secondary: '#13111c' },
          },
          error: {
            iconTheme: { primary: '#eab38a', secondary: '#13111c' },
          },
        }}
      />
    </BrowserRouter>
  </React.StrictMode>
)
