class TemperatureConverter:
    def __init__(self, temperature):
        self.prefix = temperature[0:1]
        self.temperature = temperature
    
    # Convert fahrenheit to celsius
    def fahrenheit_to_celsius(self, f_degrees):
        return (f_degrees - 32) * 5 / 9
    
    # Convert celsium to fahrenheit
    def celsius_to_fahrenheit(self, c_degrees):
        return c_degrees * 9 / 5 + 32

    def convert(self):
        if self.prefix not in ('C','F'):
            print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix")
            return
        degrees = float(self.temperature[1:])
        if self.prefix == 'F':
            convert_result = self.fahrenheit_to_celsius(degrees)
        else:
            convert_result = self.celsius_to_fahrenheit(degrees)
            
        print(f"The original temperature is {temperature}, the temperature after convert is {convert_result:.2f}")
    

# User's input for Fahrenheit should start with an uppercase "F"
# for Celsius, it should start with an uppercase "C"
temperature = input("Please input temperature degrees with corrent 'C' or 'F' prefix:")

converter = TemperatureConverter(temperature)
convert_result = converter.convert()

    
    
