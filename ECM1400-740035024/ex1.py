
def kelvin(tempreture, to_kelvin): # Making a definition which converts Celsius to Kelvin and vice versa

    if to_kelvin:                        
        return round((tempreture + 273.15),) # rountding the number to nearest whole number
    
    elif to_kelvin == False:
        return round((tempreture - 273.15),) # Returning the converted value
    
    elif to_kelvin != True and to_kelvin != False: # defaulting the value to True if the user inputs anything other than True or False
        to_kelvin == True

print(kelvin(20.8, False))