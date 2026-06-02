import create from 'zustand';
import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

export const useAuthStore = create((set) => ({
  user: null,
  token: localStorage.getItem('token'),
  loading: false,

  login: async (username, password) => {
    set({ loading: true });
    try {
      const response = await axios.post(`${API_URL}/users/token/`, {
        username,
        password,
      });
      const { access } = response.data;
      localStorage.setItem('token', access);
      
      // Obtener datos del usuario
      const userResponse = await axios.get(`${API_URL}/users/me/`, {
        headers: { Authorization: `Bearer ${access}` },
      });
      
      set({ user: userResponse.data, token: access, loading: false });
      return userResponse.data;
    } catch (error) {
      set({ loading: false });
      throw error;
    }
  },

  register: async (userData) => {
    set({ loading: true });
    try {
      const response = await axios.post(`${API_URL}/users/register/`, userData);
      set({ loading: false });
      return response.data;
    } catch (error) {
      set({ loading: false });
      throw error;
    }
  },

  checkAuth: () => {
    const token = localStorage.getItem('token');
    if (token) {
      axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    }
  },

  logout: () => {
    localStorage.removeItem('token');
    set({ user: null, token: null });
  },
}));
