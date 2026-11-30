#include <stdio.h>
#include <string.h>
#include "pico/stdlib.h"
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "telemetry_sim.h"

// Global thread-safe queue handle
static QueueHandle_t xTelemetryQueue = NULL;

/**
 * 📊 Task 1: Telemetry Data Producer
 * Runs deterministically at 1Hz to calculate engine physics and queue data
 */
void vTelemetryTask(void *pvParameters) {
    TickType_t xLastWakeTime = xTaskGetTickCount();
    const TickType_t xFrequency = pdMS_TO_TICKS(1000); // 1-second interval
    TelemetryData_t standard_payload;

    printf("[SYS] Telemetry Engine task successfully spawned.\n");

    while (true) {
        // Execute math simulation state machine
        telemetry_sim_generate_next(&standard_payload);

        // Attempt to push packet onto queue (timeout immediately if full to protect memory)
        if (xQueueSend(xTelemetryQueue, &standard_payload, (TickType_t)0) != pdPASS) {
            printf("[WARN] Telemetry queue full.\n");
        }

        // Wait deterministically for exactly 1 second from last execution check
        vTaskDelayUntil(&xLastWakeTime, xFrequency);
    }
}

/**
 * 📡 Task 2: USB Packet Consumer
 * Blocks until data arrives, formatting it specifically for gateway.py
 */
void vNetworkTask(void *pvParameters) {
    TelemetryData_t outbound_payload;

    printf("[SYS] USB Data Stream task successfully spawned.\n");

    while (true) {
        // Block indefinitely until a data structure drops into the queue
        if (xQueueReceive(xTelemetryQueue, &outbound_payload, portMAX_DELAY) == pdPASS) {

            // Format data into standard enterprise comma-separated format with the clear DATA: identifier
            // This matches exactly what your local gateway.py is listening for!
            printf("DATA:%.2f,%.1f,%.2f,%s\n",
                   outbound_payload.oil_temperature_c,
                   outbound_payload.motor_rpm,
                   outbound_payload.fluid_viscosity_cst,
                   outbound_payload.phase_string);
        }
    }
}

int main() {
    // 1. Initialize Standard I/O Immediately so the USB peripheral starts handshaking
    stdio_init_all();

    // 2. Safe bare-metal 2-second delay to let the USB connection settle on your PC
    sleep_ms(2000);

    // Initialize Standard I/O (Maps printf statements over USB back to your PC)

    printf("[BOOT] Initializing Industrial IoT Gateway USB Pipeline...\n");

    // Initialize Telemetry Simulator Core
    telemetry_sim_init();

    // Create Thread-Safe Communication Queue (Capacity for 10 sequential payloads)
    xTelemetryQueue = xQueueCreate(10, sizeof(TelemetryData_t));
    if (xTelemetryQueue == NULL) {
        return -1;
    }

    // Spawn Multi-Threaded Real-Time Tasks
    xTaskCreate(vTelemetryTask, "TelemetryEngine", 1024, NULL, 2, NULL);
    xTaskCreate(vNetworkTask,   "USBStreamer",      1024, NULL, 1, NULL);

    // Launch FreeRTOS kernel
    vTaskStartScheduler();

    while (true) {}
}

void vApplicationStackOverflowHook(TaskHandle_t xTask, char *pcTaskName) {
    while (1) {
        tight_loop_contents();
    }
}
