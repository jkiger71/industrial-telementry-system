<template>
  <nav class="navbar">
    <div class="nav-container">
      <!-- App Brand Logo -->
      <router-link to="/dashboard" class="nav-logo">
        <!-- Using ChartLine icon -->
        <font-awesome-icon :icon="['fas', 'chart-line']" class="icon-brand" /> 
        MyDashboard
      </router-link>

      <!-- Navigation Links Container -->
      <div class="nav-content">
        <!-- 1. LINKS VISIBLE ONLY WHEN LOGGED IN -->
        <ul v-if="authStore.isAuthenticated" class="nav-links">
          <li>
            <router-link to="/dashboard" active-class="active">
              <font-awesome-icon :icon="['fas', 'chart-line']" class="icon-link" /> Dashboard
            </router-link>
          </li>
          <li>
            <router-link to="/items" active-class="active">
              <font-awesome-icon :icon="['fas', 'boxes-stacked']" class="icon-link" /> Items
            </router-link>
          </li>
        </ul>

        <!-- 2. LINKS VISIBLE ONLY WHEN LOGGED OUT -->
        <ul v-else class="nav-links">
          <li>
            <router-link to="/login" active-class="active">
              <font-awesome-icon :icon="['fas', 'right-to-bracket']" class="icon-link" /> Sign In
            </router-link>
          </li>
          <li>
            <router-link to="/register" active-class="active">
              <font-awesome-icon :icon="['fas', 'user-plus']" class="icon-link" /> Register
            </router-link>
          </li>
        </ul>

        <!-- 3. USER PROFILE & ACTION SEGMENT (Logged In Only) -->
        <div v-if="authStore.isAuthenticated" class="nav-user-actions">
          <span class="user-email" v-if="authStore.user">
            <font-awesome-icon :icon="['fas', 'user']" class="icon-user" />
            {{ authStore.user.email }}
          </span>
          <button @click="handleLogout" class="btn-logout" :disabled="isLoggingOut">
            <font-awesome-icon :icon="['fas', 'right-from-bracket']" />
            {{ isLoggingOut ? ' Leaving...' : ' Log Out' }}
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()
const isLoggingOut = ref(false)

async function handleLogout() {
  isLoggingOut.value = true
  try {
    await authStore.logout()
    router.push('/login')
  } catch (err) {
    console.error('Logout failed:', err)
  } finally {
    isLoggingOut.value = false
  }
}
</script>

<style scoped>
/* Keeping your existing styles, adding explicit icon spacing rules below: */
.navbar {
  background-color: #ffffff;
  border-bottom: 1px solid #e2e8f0;
  padding: 0.75rem 1.5rem;
  font-family: system-ui, sans-serif;
  position: sticky;
  top: 0;
  z-index: 1000;
}
.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.nav-logo {
  font-size: 1.25rem;
  font-weight: 700;
  color: #333333;
  text-decoration: none;
  display: flex;
  align-items: center;
}
.icon-brand {
  color: #42b883; /* Vue Green */
  margin-right: 0.5rem;
}
.nav-content {
  display: flex;
  align-items: center;
  gap: 2rem;
}
.nav-links {
  list-style: none;
  display: flex;
  margin: 0;
  padding: 0;
  gap: 1.5rem;
}
.nav-links a {
  color: #64748b;
  text-decoration: none;
  font-weight: 500;
  font-size: 0.95rem;
  padding: 0.5rem 0.25rem;
  transition: color 0.2s ease;
  display: flex;
  align-items: center;
}
.icon-link {
  margin-right: 0.4rem;
  font-size: 0.9rem;
}
.nav-links a:hover {
  color: #42b883;
}
.nav-links a.active {
  color: #42b883;
  border-bottom: 2px solid #42b883;
}
.nav-user-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
  border-left: 1px solid #e2e8f0;
  padding-left: 1.5rem;
}
.user-email {
  font-size: 0.85rem;
  color: #64748b;
  background-color: #f1f5f9;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  display: flex;
  align-items: center;
}
.icon-user {
  margin-right: 0.35rem;
  font-size: 0.8rem;
  color: #94a3b8;
}
.btn-logout {
  background-color: #ef4444;
  color: white;
  border: none;
  padding: 0.4rem 0.85rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.2s ease;
  display: flex;
  align-items: center;
  gap: 0.35rem;
}
.btn-logout:hover {
  background-color: #dc2626;
}
.btn-logout:disabled {
  background-color: #fca5a5;
  cursor: not-allowed;
}
</style>
