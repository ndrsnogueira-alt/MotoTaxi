import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuthStore } from '../store/authStore';

export default function Navbar() {
  const { user, logout } = useAuthStore();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <nav className="bg-blue-600 text-white p-4">
      <div className="max-w-7xl mx-auto flex justify-between items-center">
        <Link to="/" className="text-2xl font-bold">
          🏍️ MotoTaxi
        </Link>
        <div className="flex gap-4 items-center">
          <span className="text-sm">{user?.first_name} {user?.last_name}</span>
          <Link to="/profile" className="hover:underline">Perfil</Link>
          <button
            onClick={handleLogout}
            className="bg-red-600 px-4 py-2 rounded hover:bg-red-700"
          >
            Salir
          </button>
        </div>
      </div>
    </nav>
  );
}
