#ifndef FOOD_TEMPERATURE_H
#define FOOD_TEMPERATURE_H

struct TemperatureResult {
  float temperature;
  bool isHot;
  const char* status;
};

float getTemperature();
bool isHot(float temperature);
TemperatureResult evaluateTemperature(float temperature);

#endif
