//YWROBOT
//Compatible with the Arduino IDE 1.0
//Library version:1.1
#include <Wire.h> 
#include <LiquidCrystal_I2C.h>
#include <Keypad.h>
#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT11 
LiquidCrystal_I2C lcd(0x27,20,4);  // set the LCD address to 0x27 for a 16 chars and 2 line display
DHT dht(DHTPIN, DHTTYPE);

void setup()
{
  Serial.begin(9600);
  dht.begin();

  lcd.init();                      // initialize the lcd 
  lcd.init();
  lcd.backlight();
}
void Press(int val){
  do{
    float h = dht.readHumidity();
  float t = dht.readTemperature();
  float f = dht.readTemperature(true);
  
  Serial.println(t);
  delay(100);
  lcd.setCursor(0, 0);
  lcd.print("Humidity: ");
  lcd.print(h);
  lcd.setCursor(0,1);
  lcd.print("Temp: ");
  lcd.print((t * 9/5)+32);
  val=analogRead(A0);
  Serial.println(val);
  if(abs(val-1020)<10){
    
    break;
  }
  }while(1);
  delay(150);
    lcd.clear();

}

void loop()
{
  
   // Print a message to the LCD.
  int val=analogRead(A0);
  //Serial.println(val);
  if(abs(val-1020)<10){
    Press(val);
  }else{
    float h = dht.readHumidity();
  float t = dht.readTemperature();
  float f = dht.readTemperature(true);
  //Serial.println("The temp is in C");
  //String test = String("["+ t+ ","+h+"]");
  Serial.print(t);
  Serial.print(" ");
  Serial.print(h);
 
  //Serial.println("The humidity is ");
  //Serial.println(h);
  Serial.println();
  lcd.setCursor(0, 0);
  lcd.print("Humidity: ");
  lcd.print(h);
  lcd.setCursor(0,1);
  lcd.print("Temp: ");
  lcd.print(t);
  }
  
   
}
