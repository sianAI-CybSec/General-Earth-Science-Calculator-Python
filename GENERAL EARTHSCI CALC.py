#CARANTO, CRISIANE JOSEF A.
#ICT - 103
#EARTH SCIENCE GENERAL CALCULATOR

#TEMPERATURE
def CtoF():
    celsius = float(input("\nEnter temperature in Celsius: "))
    fahrenheit = celsius * (9/5) + 32
    res = f"{fahrenheit:,.2f} F"
    return res

def FtoC():
    fahrenheit = float(input("\nEnter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * (5/9)
    res = f"{celsius:,.2f} C"
    return res

def CtoK():
    celsius = float(input("\nEnter temperature in Celsius: "))
    kelvin = celsius + 273.15
    res = f"{kelvin:,.2f} K"
    return res

def KtoC():
    kelvin = float(input("\nEnter temperature in Kelvin: "))
    celsius = kelvin - 273.15
    res = f"{celsius:,.2f} C"
    return res

def temperature():
    print("--TEMPERATURE CONVERSION---")
    print("1 - Celsius to Fahrenheit")
    print("2 - Fahrenheit to Celsius")
    print("3 - Celsius to Kelvin")
    print("4 - Kelvin to Celsius\n")

    choice = int(input("Enter conversion to execute: "))

    if choice == 1:
        result = CtoF()
    elif choice == 2:
        result = FtoC()
    elif choice == 3:
        result = CtoK()
    elif choice == 4:
        result = KtoC()

    return result

#======================================================================

#SPEED CONVERSION
def metsecToKmhr():
    metsec = float(input("\nEnter wind speed in meters per second: "))
    kmh = (metsec/1000)*3600
    res = f"{kmh:,.2f} km/h"
    return res

def kmhToMetsec():
    kmh = float(input("\nEnter wind speed in kilometers per hour: "))
    metsec = (kmh/3600)*1000
    res = f"{metsec:,.2f} m/s"
    return res

def kmhToMph():
    kmh = float(input("\nEnter wind speed in kilometers per hour: "))
    mph = kmh/1.60934
    res = f"{mph:,.2f} mi/h"
    return res

def mphToKmh():
    mph = float(input("\nEnter wind speed in miles per hour: "))
    kmh = mph*1.60934
    res = f"{kmh:,.2f} km/h"
    return res

def speed():
    print("--SPEED CONVERSION---")
    print("1 - Meter per second to Kilometer per hour")
    print("2 - Kilometer per hour to Meter per second")
    print("3 - Kilometer per hour to Mile per hour")
    print("4 - Mile per hour to Kilometer per hour\n")

    choice = int(input("Enter conversion to execute: "))

    if choice == 1:
        result = metsecToKmhr()
    elif choice == 2:
        result = kmhToMetsec()
    elif choice == 3:
        result = kmhToMph()
    elif choice == 4:
        result = mphToKmh()

    return result

#=======================================================================

#PRESSURE CALCULATOR
def atmTommHG():
    atm = float(input("\nEnter pressure in atmospheres: "))
    mmHg = atm * 760
    res = f"{mmHg:,.2f} mmHg"
    return res

def mmHgToAtm():
    mmHg = float(input("\nEnter pressure in millimeters of mercury: "))
    atm = mmHg/760
    res = f"{atm:,.2f} atm"
    return res

def atmToPa():
    atm = float(input("\nEnter pressure in atmospheres: "))
    Pa = atm * 101325
    res = f"{Pa:,.2f} Pa"
    return res

def paToAtm():
    Pa = float(input("\nEnter pressure in Pascals: "))
    atm = Pa/101325
    res = f"{atm:,.2f} atm"
    return res

def mmHgToPa():
    mmHg = float(input("\nEnter pressure in millimeters of mercury: "))
    Pa = mmHg*133.322
    res = f"{Pa:,.2f} Pa"
    return res

def PaTommHg():
    Pa = float(input("\nEnter pressure in Pascals: "))
    mmHg = Pa/133.322
    res = f"{mmHg:,.2f} mmHg"
    return res

def pressure():
    print("--PRESSURE CONVERSION--")
    print("1 - Atmospheres to Millimeters of Mercury")
    print("2 - Millimeters of Mercury to Atmospheres")
    print("3 - Atmospheres to Pascals")
    print("4 - Pascals to Atmospheres")
    print("5 - Millimeters of Mercury to Pascals")
    print("6 - Pascals to Millimeters of Mercury\n")

    choice = int(input("Enter conversion to execute: "))

    if choice == 1:
        result = atmTommHG()
    elif choice == 2:
        result = mmHgToAtm()
    elif choice == 3:
        result = atmToPa()
    elif choice == 4:
        result = paToAtm()
    elif choice == 5:
        result = mmHgToPa()
    elif choice == 6:
        result = PaTommHg()


    return result

#=======================================================

#RAINFALL CONVERSION
def mmToInch():
    mm = float(input("\nEnter rainfall amount in inches: "))
    inch = mm/25.4
    res = f"{inch:,.2f} inches"
    return res

def inchToMm():
    inch = float(input("\nEnter rainfall amount in millimeters: "))
    mm = inch*25.4
    res = f"{mm:,.2f} millimeters"
    return res

def rainfallAmount():
    print("--RAINFALL AMOUNT CONVERSION--")
    print("1 - Millimeters to Inches")
    print("2 - Inches to Millimeters\n")

    choice = int(input("Enter conversion to execute: "))

    if choice == 1:
        result = mmToInch()
    elif choice == 2:
        result = inchToMm()

    return result

#===================================================================
#LIST OF FUNCTIONS
#temperature()
#speed()
#pressure()
#rainfallAmount()
#===================================================================

#main interface for user input
while True:
    print("\n==GENERAL EARTH SCIENCE CALCULATOR==\n")

    try:
        calcnum = int(input("Enter number of conversions to be done: "))
        if calcnum < 0:
            raise ValueError("Invalid input, enter numeric value")
    except ValueError as e:
        print(f"Input Error: {e}")

    ctr = 0

    while ctr != calcnum:
        ctr += 1
        print("-CHOOSE CONVERSION-")
        print("1 - Temperature")
        print("2 - Speed")
        print("3 - Presure")
        print("4 - Rainfall Amount\n")

        try:
            operation = int(input("Enter conversion to be done: "))
            print("")
            if operation < 0 or operation > 4:
                raise ValueError("Invalid conversion value")
            
        except ValueError as e:
            print(f"Input Error: {e}")

        if operation == 1:
            done = temperature()
            op = 'Temperature'
        elif operation == 2:
            done = speed()
            op = 'Speed'
        elif operation == 3:
            done = pressure()
            op = 'Pressure'
        elif operation == 4:
            done = rainfallAmount()
            op = 'Rainfall Amount'

        print(f'\n-CONVERSION RESULT {ctr}-')
        print(f'OPERATION: {op}')
        print(f'Result: {done}')
        print("\n------------------------------")

    else:
        print("\n-Calculations Finished-")
        choice = input("Continue Running Calculator? (Yes/No): ").upper()
        if choice == 'YES':
            continue
        else:
            print("THANK YOU")
            break


        
