#include <WiFi.h>
#include <esp_camera.h>

#include "assistant.h"
#include "config.h"
#include "temperature.h"

namespace {

constexpr int kCameraPinPwdn = 32;
constexpr int kCameraPinReset = -1;
constexpr int kCameraPinXclk = 0;
constexpr int kCameraPinSccbSda = 26;
constexpr int kCameraPinSccbScl = 27;
constexpr int kCameraPinY9 = 35;
constexpr int kCameraPinY8 = 34;
constexpr int kCameraPinY7 = 39;
constexpr int kCameraPinY6 = 36;
constexpr int kCameraPinY5 = 21;
constexpr int kCameraPinY4 = 19;
constexpr int kCameraPinY3 = 18;
constexpr int kCameraPinY2 = 5;
constexpr int kCameraPinVsync = 25;
constexpr int kCameraPinHref = 23;
constexpr int kCameraPinPclk = 22;

String currentLanguage = "ar";

bool connectToWifi() {
  if (WiFi.status() == WL_CONNECTED) {
    return true;
  }

  if (String(WIFI_SSID).isEmpty()) {
    Serial.println("Set WIFI_SSID in config.h before connecting.");
    return false;
  }

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Connecting to Wi-Fi");

  const unsigned long startedAt = millis();
  while (WiFi.status() != WL_CONNECTED &&
         millis() - startedAt < WIFI_CONNECT_TIMEOUT_MS) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();

  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("Wi-Fi connection failed.");
    return false;
  }

  Serial.print("ESP32 IP: ");
  Serial.println(WiFi.localIP());
  return true;
}

bool initializeCamera() {
  camera_config_t config = {};
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = kCameraPinY2;
  config.pin_d1 = kCameraPinY3;
  config.pin_d2 = kCameraPinY4;
  config.pin_d3 = kCameraPinY5;
  config.pin_d4 = kCameraPinY6;
  config.pin_d5 = kCameraPinY7;
  config.pin_d6 = kCameraPinY8;
  config.pin_d7 = kCameraPinY9;
  config.pin_xclk = kCameraPinXclk;
  config.pin_pclk = kCameraPinPclk;
  config.pin_vsync = kCameraPinVsync;
  config.pin_href = kCameraPinHref;
  config.pin_sccb_sda = kCameraPinSccbSda;
  config.pin_sccb_scl = kCameraPinSccbScl;
  config.pin_pwdn = kCameraPinPwdn;
  config.pin_reset = kCameraPinReset;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;
  config.frame_size = psramFound() ? FRAMESIZE_SVGA : FRAMESIZE_CIF;
  config.jpeg_quality = psramFound() ? 12 : 15;
  config.fb_count = psramFound() ? 2 : 1;

  const esp_err_t error = esp_camera_init(&config);
  if (error != ESP_OK) {
    Serial.printf("Camera initialization failed: 0x%x\n", error);
    return false;
  }

  return true;
}

bool writeBytes(WiFiClient& client, const uint8_t* data, size_t length) {
  size_t written = 0;
  while (written < length) {
    const size_t count = client.write(data + written, length - written);
    if (count == 0) {
      return false;
    }
    written += count;
  }
  return true;
}

bool postPhoto(const uint8_t* image, size_t imageLength) {
  WiFiClient client;
  client.setTimeout(SERVER_RESPONSE_TIMEOUT_MS);

  if (!client.connect(PC_SERVER_HOST, PC_SERVER_PORT)) {
    Serial.println("Could not connect to the computer service.");
    return false;
  }

  const String boundary = "----ESP32FoodAssistantBoundary";
  const String prefix =
      "--" + boundary +
      "\r\nContent-Disposition: form-data; name=\"image\"; "
      "filename=\"esp32-cam.jpg\"\r\n"
      "Content-Type: image/jpeg\r\n\r\n";
  const String suffix =
      "\r\n--" + boundary +
      "\r\nContent-Disposition: form-data; name=\"language\"\r\n\r\n" +
      currentLanguage + "\r\n--" + boundary + "--\r\n";
  const size_t contentLength = prefix.length() + imageLength + suffix.length();

  client.print("POST ");
  client.print(PC_SERVER_PATH);
  client.println(" HTTP/1.1");
  client.print("Host: ");
  client.print(PC_SERVER_HOST);
  client.print(":");
  client.println(PC_SERVER_PORT);
  client.print("Content-Type: multipart/form-data; boundary=");
  client.println(boundary);
  client.print("Content-Length: ");
  client.println(contentLength);
  client.println("Connection: close");
  client.println();

  if (client.print(prefix) != prefix.length() ||
      !writeBytes(client, image, imageLength) ||
      client.print(suffix) != suffix.length()) {
    Serial.println("Failed while sending the image.");
    client.stop();
    return false;
  }

  const String statusLine = client.readStringUntil('\n');
  Serial.print("Service response: ");
  Serial.println(statusLine);
  const int firstSpace = statusLine.indexOf(' ');
  const int statusCode =
      firstSpace >= 0 ? statusLine.substring(firstSpace + 1).toInt() : 0;

  while (client.connected()) {
    const String header = client.readStringUntil('\n');
    if (header == "\r" || header.length() == 0) {
      break;
    }
  }

  String responseBody;
  unsigned long lastDataAt = millis();
  while (client.connected() || client.available()) {
    while (client.available()) {
      const char value = static_cast<char>(client.read());
      if (responseBody.length() < MAX_RESPONSE_BYTES) {
        responseBody += value;
      }
      lastDataAt = millis();
    }
    if (millis() - lastDataAt > SERVER_RESPONSE_TIMEOUT_MS) {
      break;
    }
    delay(1);
  }

  client.stop();
  Serial.println("Analysis result:");
  Serial.println(responseBody);
  return statusCode >= 200 && statusCode < 300;
}

void captureAndAnalyze() {
  if (!connectToWifi()) {
    return;
  }

  camera_fb_t* frame = esp_camera_fb_get();
  if (frame == nullptr) {
    Serial.println("Could not capture an image.");
    return;
  }

  Serial.printf("Captured %u bytes.\n", static_cast<unsigned int>(frame->len));
  const bool sent = postPhoto(frame->buf, frame->len);
  esp_camera_fb_return(frame);

  if (!sent) {
    Serial.println("Image analysis request failed.");
  }
}

void printTemperature() {
  const TemperatureResult result = evaluateTemperature(getTemperature());
  Serial.printf("Temperature: %.1f C\n", result.temperature);
  Serial.println(getMessage(currentLanguage.c_str(), result.status));
}

void printHelp() {
  Serial.println();
  Serial.println("Commands: c = capture and analyze, t = check temperature,");
  Serial.println("          l = switch language, h = show this help");
}

}  // namespace

void setup() {
  Serial.begin(115200);
  delay(500);

  Serial.println();
  Serial.println(getMessage(currentLanguage.c_str(), "welcome"));

  if (!initializeCamera()) {
    Serial.println("Check the AI Thinker ESP32-CAM board and camera wiring.");
    return;
  }

  connectToWifi();
  printHelp();
}

void loop() {
  if (!Serial.available()) {
    delay(10);
    return;
  }

  const char command = static_cast<char>(Serial.read());
  if (command == 'c' || command == 'C') {
    captureAndAnalyze();
  } else if (command == 't' || command == 'T') {
    printTemperature();
  } else if (command == 'l' || command == 'L') {
    currentLanguage = currentLanguage == "ar" ? "en" : "ar";
    Serial.println(getMessage(currentLanguage.c_str(), "welcome"));
  } else if (command == 'h' || command == 'H') {
    printHelp();
  }
}
