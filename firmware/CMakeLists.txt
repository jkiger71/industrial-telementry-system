cmake_minimum_required(VERSION 3.13)

include(pico_sdk_import.cmake)

project(industrial_telemetry C CXX ASM)
set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)

# 1. Initialize the Raspberry Pi Pico SDK
pico_sdk_init()

# ====================================================================
# OFFICIAL FREERTOS CONFIGURATION MAP
# ====================================================================
# Tell the Pico SDK and FreeRTOS where the source code is located
set(FREERTOS_KERNEL_PATH "${CMAKE_CURRENT_SOURCE_DIR}/FreeRTOS-Kernel" CACHE PATH "")

# Create the config target that FreeRTOS looks for to read your config file
add_library(freertos_config INTERFACE)
target_include_directories(freertos_config SYSTEM INTERFACE
		${CMAKE_CURRENT_SOURCE_DIR} # Assumes FreeRTOSConfig.h is in root folder
)

# Tell CMake to pull in the RP2040 FreeRTOS port subdirectory
# (Assuming your FreeRTOS-Kernel folder has the official Raspberry Pi port subfolder)
add_subdirectory(${FREERTOS_KERNEL_PATH}/portable/ThirdParty/GCC/RP2040 FreeRTOS-Kernel)

# Define your main executable target with only YOUR application code
add_executable(pico_iot_app
		src/main.c
		src/telemetry_sim.c
		src/telemetry_sim.h
		src/main.h
		src/secrets.h
		src/lwipopts.h
		src/Sensors.c
		src/Sensors.h
)

# Bind your executable to the Pico libraries AND the native FreeRTOS targets
target_link_libraries(pico_iot_app
		pico_stdlib
		freertos_config
		FreeRTOS-Kernel-Heap4   # Links the automated OS kernel using Heap 4 management
)

# Route standard output over the physical USB cable interface
pico_enable_stdio_usb(pico_iot_app 1)
pico_enable_stdio_uart(pico_iot_app 0)

# Generate the final .uf2 binary file for flash loading
pico_add_extra_outputs(pico_iot_app)
