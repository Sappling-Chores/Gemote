#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_LSM6DSOX.h>
#include <USB.h>

Adafruit_LSM6DSOX imu;
const uint8_t IMU_ADDR = 0x6B;   // SD0 high
const int FLEX_PIN = 2;

const float G = 9.80665f;
const float RAD2DEG = 57.2957795f;

void setup() {

  Serial.begin(115200);   // starts the CDC endpoint
  delay(1000);

  Wire.begin();           // defaults to GPIO5/GPIO6
  Wire.setClock(400000);

  while (!imu.begin_I2C(IMU_ADDR, &Wire)) {
    Serial.println("LSM6DSO not found. Check wiring, CS high, SD0 address.");
    delay(1000);
  }
  Serial.println("LSM6DSO found");

  imu.setAccelRange(LSM6DS_ACCEL_RANGE_4_G);
  imu.setGyroRange(LSM6DS_GYRO_RANGE_500_DPS);
  imu.setAccelDataRate(LSM6DS_RATE_104_HZ);
  imu.setGyroDataRate(LSM6DS_RATE_104_HZ);
}

void loop() {
  int flex = analogRead(FLEX_PIN);
  sensors_event_t accel, gyro, temp;
  imu.getEvent(&accel, &gyro, &temp);

  Serial.printf("%6.3f, %6.3f, %6.3f, %6.2f, %6.2f, %6.2f, %d\n",
                accel.acceleration.x / G, accel.acceleration.y / G, accel.acceleration.z / G,
                gyro.gyro.x * RAD2DEG, gyro.gyro.y * RAD2DEG, gyro.gyro.z * RAD2DEG,
                flex);
  delay(20);   // ~50 Hz
}