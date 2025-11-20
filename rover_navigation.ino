#include <Arduino.h>
#define MOTOR_LEFT_PWM 18
#define MOTOR_RIGHT_PWM 19
void setup() {
    Serial.begin(115200);
    pinMode(MOTOR_LEFT_PWM, OUTPUT);
    pinMode(MOTOR_RIGHT_PWM, OUTPUT);
    Serial.println("[ROVER] Spatial Obstacle Navigation Engine Active.");
}
void loop() {
    delay(100);
}
