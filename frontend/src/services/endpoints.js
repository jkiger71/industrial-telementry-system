//import axios from 'axios'
import apiClient from './axios';
/*const api = axios.create({
baseURL: import.meta.env.VITE_APP_ROOT_API
});*/
export default {

  login(data) {
    return apiClient.post("api/login/",data);
  },
  logout(token) {
    return apiClient.post("api/logout/", {}, {
      headers: {
      'Authorization': `Token ${token}`
      }
    });
  },
  getDashboard() {
    return apiClient.get("api/myapp/dashboard/")
  },

  createItem(payload) {
    return apiClient.post("api/myapp/items/", payload)
  },

  getItemDetails(id) {
    return apiClient.get(`api/myapp/items/${id}/`)
  },

  updateItem(id, payload) {
    return apiClient.put(`api/myapp/items/${id}/`, payload)
  },

  deleteItem(id) {
    return apiClient.delete(`api/myapp/items/${id}/`)
  }
}