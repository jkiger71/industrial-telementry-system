<template>
  <div class="auth-container">
    <div class="auth-card">
      <h2>Create Account</h2>
      <p class="subtitle">Join us by filling out the form details below</p>

      <form @submit.prevent="handleRegister">
        <!-- Backend Multi-field / String Error Handling Component -->
        <div v-if="authStore.error" class="error-banner">
          <div v-if="typeof authStore.error === 'object'">
            <ul class="error-list">
              <li v-for="(errors, field) in authStore.error" :key="field">
                <strong>{{ field }}:</strong> {{ Array.isArray(errors) ? errors[0] : errors }}
              </li>
            </ul>
          </div>
          <div v-else>
            {{ authStore.error }}
          </div>
        </div>

        <div class="form-group">
          <label for="reg-username">Username</label>
          <input 
            v-model="form.username" 
            type="text" 
            id="reg-username" 
            required 
            placeholder="Choose a username"
            :disabled="authStore.loading"
          />
        </div>

        <div class="form-group">
          <label for="reg-email">Email Address</label>
          <input 
            v-model="form.email" 
            type="email" 
            id="reg-email" 
            required 
            placeholder="you@example.com"
            :disabled="authStore.loading"
          />
        </div>

        <div class="form-group">
          <label for="reg-password">Password</label>
          <input 
            v-model="form.password" 
            type="password" 
            id="reg-password" 
            required 
            placeholder="Create password"
            :disabled="authStore.loading"
          />
        </div>

        <div class="form-group">
          <label for="confirm-password">Confirm Password</label>
          <input 
            v-model="form.confirmPassword" 
            type="password" 
            id="confirm-password" 
            required 
            placeholder="Repeat password"
            :disabled="authStore.loading"
          />
          <span v-if="passwordsDoNotMatch" class="inline-error">
            Passwords do not match
          </span>
        </div>

        <button 
          type="submit" 
          class="btn-submit" 
          :disabled="authStore.loading || passwordsDoNotMatch"
        >
          {{ authStore.loading ? 'Creating account...' : 'Register' }}
        </button>
      </form>

      <p class="footer-text">
        Already have an account? 
        <router-link to="/login">Sign in here</router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { reactive, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const passwordsDoNotMatch = computed(() => {
  return form.password && form.confirmPassword && form.password !== form.confirmPassword
})

async function handleRegister() {
  if (passwordsDoNotMatch.value) return

  try {
    await authStore.register({
      username: form.username,
      email: form.email,
      password: form.password
    })
    
    // Redirect to login after successful account generation
    router.push('/login')
  } catch (err) {
    console.error('Registration submission error:', err)
  }
}
</script>

<style scoped>
/* Scoped styles map with Login view structure patterns */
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
.error-list { margin: 0; padding-left: 1.2rem; text-align: left; }
.inline-error { color: #d32f2f; font-size: 0.75rem; margin-top: 0.25rem; font-weight: 500; }
.footer-text { margin-top: 1.5rem; font-size: 0.85rem; color: #666; }
a { color: #42b883; text-decoration: none; font-weight: bold; }
a:hover { text-decoration: underline; }
</style>
