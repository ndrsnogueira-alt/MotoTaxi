import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const ridesService = {
  requestRide: async (data) => {
    const response = await axios.post(`${API_URL}/rides/rides/request_ride/`, data);
    return response.data;
  },

  getMyRides: async () => {
    const response = await axios.get(`${API_URL}/rides/rides/my_rides/`);
    return response.data;
  },

  getAvailableRides: async () => {
    const response = await axios.get(`${API_URL}/rides/rides/available_rides/`);
    return response.data;
  },

  acceptRide: async (rideId) => {
    const response = await axios.post(`${API_URL}/rides/rides/${rideId}/accept_ride/`);
    return response.data;
  },

  startRide: async (rideId) => {
    const response = await axios.post(`${API_URL}/rides/rides/${rideId}/start_ride/`);
    return response.data;
  },

  completeRide: async (rideId) => {
    const response = await axios.post(`${API_URL}/rides/rides/${rideId}/complete_ride/`);
    return response.data;
  },

  cancelRide: async (rideId, reason) => {
    const response = await axios.post(`${API_URL}/rides/rides/${rideId}/cancel_ride/`, { reason });
    return response.data;
  },

  trackLocation: async (rideId, latitude, longitude) => {
    const response = await axios.post(`${API_URL}/rides/tracking/track_location/`, {
      ride_id: rideId,
      latitude,
      longitude,
    });
    return response.data;
  },
};
