import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import { useAuthStore } from './store/authStore';

// Pages
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import PassengerDashboard from './pages/PassengerDashboard';
import DriverDashboard from './pages/DriverDashboard';
import RideDetailsPage from './pages/RideDetailsPage';
import ProfilePage from './pages/ProfilePage';
import AdminDashboard from './pages/AdminDashboard';

// Components
import PrivateRoute from './components/PrivateRoute';
import Navbar from './components/Navbar';

function App() {
  const { user, token, checkAuth } = useAuthStore();

  useEffect(() => {
    checkAuth();
  }, []);

  return (
    <Router>
      <Toaster position="top-right" />
      {token && <Navbar />}
      <Routes>
        {/* Rutas públicas */}
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />

        {/* Rutas privadas */}
        <Route
          path="/passenger"
          element={<PrivateRoute allowedRoles={['passenger']}><PassengerDashboard /></PrivateRoute>}
        />
        <Route
          path="/driver"
          element={<PrivateRoute allowedRoles={['driver']}><DriverDashboard /></PrivateRoute>}
        />
        <Route
          path="/ride/:id"
          element={<PrivateRoute><RideDetailsPage /></PrivateRoute>}
        />
        <Route
          path="/profile"
          element={<PrivateRoute><ProfilePage /></PrivateRoute>}
        />
        <Route
          path="/admin"
          element={<PrivateRoute allowedRoles={['admin']}><AdminDashboard /></PrivateRoute>}
        />

        {/* Ruta por defecto */}
        <Route path="/" element={token ? <Navigate to={`/${user?.role}`} /> : <Navigate to="/login" />} />
      </Routes>
    </Router>
  );
}

export default App;
