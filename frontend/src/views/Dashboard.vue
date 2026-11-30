<template>
  <div class="telemetry-container">
    <header class="dashboard-header">
      <h2>📟 Industrial IoT Gateway</h2>
      <div class="status-badge" :class="connectionStatus.toLowerCase()">
        ● Link: {{ connectionStatus }}
      </div>
    </header>

    <!-- Operational State Banner -->
    <div class="phase-banner" :class="telemetry.phase_string.toLowerCase()">
      Operational Phase: <strong>{{ telemetry.phase_string }}</strong>
      <span v-if="telemetry.anomaly_flag" class="alert-flash">⚠️ SYSTEM CRITICAL ANOMALY</span>
    </div>

    <!-- Live Telemetry Gauges Grid -->
    <div class="gauge-grid">
      <!-- Temperature Gauge -->
      <div class="gauge-card">
        <div class="card-label">🔥 Oil Temperature</div>
        <div class="card-value">{{ telemetry.oil_temperature_c.toFixed(2) }} <span class="unit">°C</span></div>
      </div>

      <!-- RPM Gauge -->
      <div class="gauge-card">
        <div class="card-label">⚙️ Motor Speed</div>
        <div class="card-value">{{ telemetry.motor_rpm.toFixed(1) }} <span class="unit">RPM</span></div>
      </div>

      <!-- Viscosity Gauge -->
      <div class="gauge-card">
        <div class="card-label">💧 Fluid Viscosity</div>
        <div class="card-value">{{ telemetry.fluid_viscosity_cst.toFixed(2) }} <span class="unit">cSt</span></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onBeforeUnmount } from 'vue'

const connectionStatus = ref('DISCONNECTED')
const telemetry = reactive({
  oil_temperature_c: 0.0,
  motor_rpm: 0.0,
  fluid_viscosity_cst: 0.0,
  phase_string: 'OFFLINE',
  anomaly_flag: false
})

let socket = null

onMounted(() => {
  connectionStatus.value = 'CONNECTING...'
  
  // Point straight to Daphne's routed channel path we established earlier
  socket = new WebSocket('ws://localhost:8000/ws/telemetry/')

  socket.onopen = () => {
    connectionStatus.value = 'CONNECTED'
    console.log('[WS] Real-Time channel pipe open.')
  }

  socket.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data)
      console.log("📥 Raw Data Packet Received Over WebSocket:", data) // Open Browser DevTools (F12) to see this!
      
      // ✅ SYNCED: Match keys exactly with what gateway.py produces
      telemetry.oil_temperature_c = data.oil_temperature_c
      telemetry.motor_rpm = data.motor_rpm
      telemetry.fluid_viscosity_cst = data.fluid_viscosity_cst
      telemetry.phase_string = data.phase_string
      telemetry.anomaly_flag = data.anomaly_flag === 1 || data.anomaly_flag === true
    } catch (err) {
      console.error('[WS] Error processing telemetry event packet:', err)
    }
  }

  socket.onclose = () => {
    connectionStatus.value = 'DISCONNECTED'
    console.log('[WS] Real-Time channel pipe severed.')
  }
})

onBeforeUnmount(() => {
  if (socket) socket.close()
})
</script>

<style scoped>
.telemetry-container { font-family: system-ui, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
.dashboard-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #eaeaea; padding-bottom: 1rem; }
.status-badge { font-weight: bold; padding: 0.4rem 0.8rem; border-radius: 20px; font-size: 0.85rem; }
.status-badge.connected { background: #e6f4ea; color: #137333; }
.status-badge.disconnected { background: #fce8e6; color: #c5221f; }
.phase-banner { padding: 1rem; border-radius: 8px; margin: 1.5rem 0; font-weight: 500; background: #f8f9fa; border-left: 5px solid #6c757d; }
.phase-banner.testing { border-left-color: #0d6efd; background: #e7f1ff; }
.phase-banner.critical_anomaly { border-left-color: #dc3545; background: #f8d7da; color: #842029; }
.gauge-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1.5rem; }
.gauge-card { background: #ffffff; padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); border: 1px solid #f0f0f0; }
.card-label { font-size: 0.9rem; color: #666; font-weight: 600; text-transform: uppercase; margin-bottom: 0.5rem; }
.card-value { font-size: 2.2rem; font-weight: 700; color: #212529; }
.unit { font-size: 1.2rem; font-weight: 400; color: #6c757d; }
.alert-flash { float: right; animation: flash 1s infinite; font-weight: bold; }
@keyframes flash { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
</style>
