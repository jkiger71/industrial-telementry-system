//
// Created by kiger on 9/26/2026.
//

#include "Sensors.h"
#include "hardware/adc.h"

void init_sensors() {
    adc_init();
    adc_set_temp_sensor_enabled(true);
}

float read_internal_temperature() {
    adc_select_input(4);
    uint16_t raw = adc_read();

    // Convert 12-bit raw ADC to voltage (3.3V reference)
    float voltage = raw * 3.3f / (1 << 12);
    // Standard conversion formula for the RP2040 internal temp sensor
    float temperature = 27.0f - (voltage - 0.706f) / 0.001721f;
    return temperature;
}
