#creating a temperature converter
print("WELCOME TO TEMPERATURE CONVERTER")
celsius=int(input("enter the temperature value:"))
#converting celsisu to forenheit
forenheit=(celsius*9/5)+32
print("temperature in forenheit:",forenheit)
#converting forenhiet to celsius
celsius=(forenheit-32)*5/9
print("temperatur in celsius:",celsius)
#converting from celsius to kelvin
kelvin=celsius+273.15
print("temperature in kelvin:",kelvin)
#converting from kelvin to celsius
kelvin_to_celsius=kelvin-273.15
print("temperature from kelvin to celsius:",kelvin_to_celsius)
#converting from forenheit to kelvin
forenheit_to_kelvin=(forenheit-32)*5/9+273.15
print("temperature from forenheit to kelvin:",forenheit_to_kelvin)
#converting from kelvin to foreheit
kelvin_to_forenheit=(kelvin-273.15)*9/5+32
print("temperature from kelvin to forenheit:",kelvin_to_forenheit)

