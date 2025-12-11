#include <Servo.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

const int BUZZER = 3;
const int BUILDING_LIGHTS = 9;
const int RED_SKY = 10;
const int WHITE_SKY = 11;
const int FENCE = 12;

Servo fence;
int fence_init = 140;
int fence_close = 100;
int fence_open = 140;

LiquidCrystal_I2C lcd(0x27, 16, 2); 

void setup() {
  Serial.begin(9600); 

  pinMode(BUZZER, OUTPUT);
  pinMode(BUILDING_LIGHTS, OUTPUT);
  pinMode(RED_SKY, OUTPUT);
  pinMode(WHITE_SKY, OUTPUT);
  pinMode(FENCE, OUTPUT);

  fence.attach(FENCE);
  fence.write(fence_init);

  digitalWrite(BUZZER, LOW);
  digitalWrite(RED_SKY, LOW);
  digitalWrite(BUILDING_LIGHTS, LOW);
  digitalWrite(WHITE_SKY, HIGH);

  lcd.init();
  lcd.backlight();
  lcd.print("");
}

void loop() {
  if (Serial.available()) { 
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "KNOWN") {
        known();
    } else if (command == "UNKNOWN") {
        unknown();
    } else if (command == "NEITHER") {
        neither();
    } else if (command == "BOTH") {
        both();
    }
  }
}


void known() {
  digitalWrite(BUZZER, LOW);
  digitalWrite(RED_SKY, LOW);
  digitalWrite(BUILDING_LIGHTS, HIGH);
  digitalWrite(WHITE_SKY, HIGH);

  fence.write(fence_open);

  lcd.setCursor(0, 0);
  lcd.print("    You are     ");
  lcd.setCursor(0, 1);
  lcd.print("  welcome here. ");
}

void unknown() {
  digitalWrite(WHITE_SKY, LOW);
  digitalWrite(BUILDING_LIGHTS, LOW);

  lcd.setCursor(0, 0);
  lcd.print("    I do not    ");
  lcd.setCursor(0, 1);
  lcd.print("    know you.   ");

  fence.write(fence_close);

  analogWrite(BUZZER, 40);
  digitalWrite(RED_SKY, HIGH);
  delay(1000);
  analogWrite(BUZZER, 0);
  digitalWrite(RED_SKY, LOW);
}

void neither() {
  fence.write(fence_init);
  digitalWrite(BUZZER, LOW);
  digitalWrite(RED_SKY, LOW);
  digitalWrite(BUILDING_LIGHTS, LOW);
  digitalWrite(WHITE_SKY, HIGH);

  lcd.setCursor(0, 0);
  lcd.print("There is nobody ");
  lcd.setCursor(0, 1);
  lcd.print("      here.     ");
}

void both() {
  lcd.setCursor(0, 0);
  lcd.print("   You do not   ");
  lcd.setCursor(0, 1);
  lcd.print("belong together.");

  digitalWrite(WHITE_SKY, HIGH);
  digitalWrite(BUILDING_LIGHTS, HIGH);

  fence.write(fence_close);
  digitalWrite(BUZZER, HIGH);
  digitalWrite(RED_SKY, HIGH);
  delay(1000);
  fence.write(fence_open);
  digitalWrite(BUZZER, LOW);
  digitalWrite(RED_SKY, LOW);
}