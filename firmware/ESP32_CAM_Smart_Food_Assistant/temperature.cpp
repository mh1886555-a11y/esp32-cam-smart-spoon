#include "temperature.h"

namespace {
constexpr float kHotThresholdCelsius = 60.0f;
constexpr float kSimulatedTemperatureCelsius = 25.0f;
}

float getTemperature() {
  return kSimulatedTemperatureCelsius;
}

bool isHot(float temperature) {
  return temperature >= kHotThresholdCelsius;
}

TemperatureResult evaluateTemperature(float temperature) {
  const bool hot = isHot(temperature);
  return {temperature, hot, hot ? "hot" : "safe"};
}
