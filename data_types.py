#Numbers
whole_number = 100
print("Whole number: ", whole_number)

#Floats (decimal numbers)
float_number = 3.142
print("Decimal number: ", float_number)

#Character - single symbol or number enclosed in quotes
my_char = '3'
print("Character: ", my_char)

#String - grouped characters inside quotes
user_name = "Lewis Mwanza"
print("String: ", user_name)

#Boolean - Keywords True or False
boolean_true = True
boolean_false = False
print("Boolean True: ", boolean_true, "\nBoolean False: ", boolean_false)

#List - comma separated values in []
grades = [55, 85, 99, 100, 70]
print(grades[0])
grades.append(200)

#Tuple
my_tuple = (100, 200, 300)
print("Tuple: ", my_tuple)

#Set
my_set = {100, 200, 300, 400}
print("Set: ", my_set)

#Dictionary
my_dictionary = {
    "name": "Lewis Mwanza",
    "program": "Engineering",
    "school": "ICU"
}

#Memory data types
my_byte = b"Hello"
print("Byte H: ", my_byte[0])
print("Byte e: ", my_byte[0])

byte_arrays = bytearray(b"Hello")
print("Byte array: ", byte_arrays[0])

my_memoryview = memoryview(byte_arrays)
print("Memory view of byet array: ", my_memoryview[0])

#None - empty (null)
my_none = None
print("None: ", my_none)

