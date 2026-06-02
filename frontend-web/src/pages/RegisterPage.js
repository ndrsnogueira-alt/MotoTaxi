import React from 'react';
import { Link } from 'react-router-dom';

export default function RegisterPage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-md">
        <h1 className="text-3xl font-bold mb-6 text-center">Crear Cuenta</h1>
        <form className="space-y-4">
          <div>
            <label className="block text-gray-700">Nombre</label>
            <input type="text" className="w-full px-4 py-2 border rounded-lg" />
          </div>
          <div>
            <label className="block text-gray-700">Correo</label>
            <input type="email" className="w-full px-4 py-2 border rounded-lg" />
          </div>
          <div>
            <label className="block text-gray-700">Teléfono</label>
            <input type="tel" className="w-full px-4 py-2 border rounded-lg" />
          </div>
          <div>
            <label className="block text-gray-700">Tipo de Usuario</label>
            <select className="w-full px-4 py-2 border rounded-lg">
              <option>Pasajero</option>
              <option>Conductor</option>
            </select>
          </div>
          <button type="submit" className="w-full bg-blue-600 text-white py-2 rounded-lg">
            Registrarse
          </button>
        </form>
        <p className="mt-4 text-center text-gray-600">
          ¿Ya tienes cuenta? <Link to="/login" className="text-blue-600 hover:underline">Inicia sesión</Link>
        </p>
      </div>
    </div>
  );
}
