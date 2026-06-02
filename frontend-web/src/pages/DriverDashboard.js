import React from 'react';

export default function DriverDashboard() {
  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold mb-6">Dashboard del Conductor</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <div className="bg-white p-6 rounded-lg shadow-md">
            <p className="text-gray-600">Viajes Completados</p>
            <p className="text-3xl font-bold">12</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <p className="text-gray-600">Calificación</p>
            <p className="text-3xl font-bold">⭐ 4.8</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <p className="text-gray-600">Ingresos Hoy</p>
            <p className="text-3xl font-bold">S/. 150</p>
          </div>
        </div>

        <div className="bg-white p-6 rounded-lg shadow-md">
          <h2 className="text-xl font-bold mb-4">Viajes Disponibles</h2>
          <p className="text-gray-600">No hay viajes disponibles</p>
        </div>
      </div>
    </div>
  );
}
