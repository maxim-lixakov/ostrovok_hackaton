import { useEffect } from 'react'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import HomePage from './pages/HomePage'
import SignInPage from './pages/SignInPage'
import LowRatingGuestPage from './pages/LowRatingGuestPage'
import SecretGuestPage from './pages/SecretGuestPage'
import ProfilePage from './pages/ProfilePage'
import VisitHistoryPage from './pages/VisitHistoryPage'
import EstimationPage from './pages/EstimationPage'
import HotelSelectionPage from './pages/HotelSelectionPage'
import ActiveBookingsPage from './pages/ActiveBookingsPage'
import PendingReservationPage from './pages/PendingReservationPage'
import OngoingReservationPage from './pages/OngoingReservationPage'
import PrivateRoute from './routes/PrivateRoute'
import { initTelegramIntegration } from './lib/telegram'

export default function App() {
  useEffect(() => {
    initTelegramIntegration()
  }, [])

  const base = import.meta.env.VITE_APP_BASE || '/'

  return (
    <BrowserRouter basename={base}>
      <Routes>
        <Route path="/" element={<PrivateRoute><HomePage /></PrivateRoute>} />
        <Route path="/signin" element={<SignInPage />} />
        <Route path="/low-rating-guest" element={<LowRatingGuestPage />} />
        <Route path="/secret-guest" element={<PrivateRoute><SecretGuestPage /></PrivateRoute>} />
        <Route path="/profile" element={<PrivateRoute><ProfilePage /></PrivateRoute>} />
        <Route path="/visit-history" element={<PrivateRoute><VisitHistoryPage /></PrivateRoute>} />
        <Route path="/estimation/:id" element={<PrivateRoute><EstimationPage /></PrivateRoute>} />
        <Route path="/hotel-selection" element={<PrivateRoute><HotelSelectionPage /></PrivateRoute>} />
        <Route path="/active-bookings" element={<PrivateRoute><ActiveBookingsPage /></PrivateRoute>} />
        <Route path="/pending-reservation/:id" element={<PrivateRoute><PendingReservationPage /></PrivateRoute>} />
        <Route path="/ongoing-reservation/:id" element={<PrivateRoute><OngoingReservationPage /></PrivateRoute>} />
      </Routes>
    </BrowserRouter>
  )
}
