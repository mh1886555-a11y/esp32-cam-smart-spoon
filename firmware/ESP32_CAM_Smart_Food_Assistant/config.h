#ifndef FOOD_ASSISTANT_CONFIG_H
#define FOOD_ASSISTANT_CONFIG_H

// Set these values for your local Wi-Fi network and computer.
constexpr char WIFI_SSID[] = "YOUR_WIFI_NAME";
constexpr char WIFI_PASSWORD[] = "YOUR_WIFI_PASSWORD";
constexpr char PC_SERVER_HOST[] = "192.168.1.100";
constexpr uint16_t PC_SERVER_PORT = 5000;
constexpr char PC_SERVER_PATH[] = "/api/analyze";

constexpr unsigned long WIFI_CONNECT_TIMEOUT_MS = 20000;
constexpr unsigned long SERVER_RESPONSE_TIMEOUT_MS = 30000;
constexpr size_t MAX_RESPONSE_BYTES = 4096;

#endif
