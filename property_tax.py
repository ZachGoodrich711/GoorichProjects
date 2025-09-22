#ET2100
#Zach Goodrich and Miles Werchowski
# Ask for property value and return vairous variables 


ASSESSMENT_PERCENTAGE=0.60
PRIMARY_TAX_RATE=.72
SECONDARY_TAX_RATE=1.07

def get_valid_property_value():
    while True:
        try:
            property_value=(float(input("What is the actual value of your property? ")))
            if property_value<0:
                print("Value cannot be less than zero")
            else:
                return property_value
        except ValueError:
            print("test")
def get_valid_residance_status():
    while True:
        response=input("Is this a primary resideence ")
        if response=='y' or 'Y':
            return True
        elif response=='n' or 'N':
            return False
        else:
            print("Error, only enter y or n")
def calculate_property_tax(property_value,is_primary_residence):
    assessed_value=property_value*ASSESSMENT_PERCENTAGE
    tax_rate=PRIMARY_TAX_RATE if is_primary_residence else SECONDARY_TAX_RATE
    property_tax=(assessed_value/100)*tax_rate
    print(f"{assessed_value:.2f}",f"{property_tax:.2f}")

def main():
    property_value = get_valid_property_value()
    is_primary_residence = get_valid_residance_status()
    calculate_property_tax(property_value,is_primary_residence)
main()