<template>
  <div class="auth-container">
    <div class="auth-card">
      <h2>Welcome Back</h2>
      <p class="subtitle">Please sign in to your account</p>

      <form @submit.prevent="handleLogin">
        <!-- Error Message Notification -->
        <div v-if="authStore.error" class="error-banner">
          {{ authStore.error }}
        </div>

        <div class="form-group">
          <label for="username">Username</label>
          <input 
            v-model="form.username" 
            type="text" 
            id="username" 
            required 
            placeholder="Enter your username"
            :disabled="authStore.loading"
          />
        </div>

        <div class="form-group">
          <label for="password">Password</label>
          <input 
            v-model="form.password" 
            type="password" 
            id="password" 
            required 
            placeholder="Enter your password"
            :disabled="authStore.loading"
          />
        </div>

        <button type="submit" class="btn-submit" :disabled="authStore.loading">
          {{ authStore.loading ? 'Logging in...' : 'Sign In' }}
        </button>
      </form>

      <p class="footer-text">
        Don't have an account? 
        <router-link to="/register">Register here</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const form = reactive({
  username: '',
  password: ''
})

async function handleLogin() {
  try {
    await authStore.login({
      username: form.username,
      password: form.password
    })
    // Push the user to a dashboard/home page upon successful authentication
    router.push('/dashboard')
  } catch (err) {
    // Error is handled cleanly inside the Pinia store UI binding
    console.error('Login form error:', err)
  }
}
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
  font-family: system-ui, sans-serif;
}
.auth-card {
  background: #ffffff;
  padding: 2.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
  width: 100%;
  max-width: 400px;
}
h2 { margin-bottom: 0.5rem; color: #333; }
.subtitle { color: #666; margin-bottom: 2rem; font-size: 0.9rem; }
.form-group { margin-bottom: 1.25rem; display: flex; flex-direction: column; text-align: left; }
label { font-weight: 600; font-size: 0.85rem; color: #444; margin-bottom: 0.5rem; }
input { padding: 0.75rem; border: 1px solid #ccc; border-radius: 6px; font-size: 1rem; }
input:focus { outline: none; border-color: #42b883; }
.btn-submit { background: #42b883; color: white; border: none; padding: 0.75rem; width: 100%; border-radius: 6px; font-size: 1rem; font-weight: bold; cursor: pointer; transition: background 0.2s; margin-top: 1rem; }
.btn-submit:hover { background: #359f70; }
.btn-submit:disabled { background: #a2dec2; cursor: not-allowed; }
.error-banner { background: #ffebeb; color: #d32f2f; padding: 0.75rem; border-radius: 6px; font-size: 0.85rem; margin-bottom: 1.5rem; border: 1px solid #ffccd0; }
.footer-text { margin-top: 1.5rem; font-size: 0.85rem; color: #666; }
a { color: #42b883; text-decoration: none; font-weight: bold; }
a:hover { text-decoration: underline; }
</style>
