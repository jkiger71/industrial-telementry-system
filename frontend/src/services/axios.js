import axios from 'axios';
import { useAuthStore } from '@/stores/auth';
import router from '@/router';

const apiClient = axios.create({
  baseURL:  import.meta.env.VITE_APP_ROOT_API,
  headers: {
    'Content-Type': 'application/json',
  }
});

apiClient.interceptors.request.use(
  (config) => {
    // We grab the token directly from localStorage to avoid circular dependency issues with Pinia during boot
    const token = localStorage.getItem('token');
    
    if (token) {
      // Must match Django's rest_framework.authtoken expected format: "Token <key>"
      config.headers.Authorization = `Token ${token}`;
    }
    
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

apiClient.interceptors.response.use(
  (response) => {
    // If the request succeeds, just return the response untouched
    return response;
  },
  (error) => {
    // If Django returns a 401 Unauthorized, the user's token is invalid or expired
    if (error.response && error.response.status === 401) {
      const authStore = useAuthStore();
      
      // Wipe the invalid local data out of Pinia & LocalStorage
      authStore.logout(); 
      
      // Force boot them back to the login page
      router.push('/login'); 
    }
    
    return Promise.reject(error);
  }
);

export default apiClient;
