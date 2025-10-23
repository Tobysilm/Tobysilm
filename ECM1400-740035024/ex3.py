def palindrome_detector(phrase):
#'''This funtion detects if a phrase is a palindrome.
#
#The cleaned phrase takes out all non-alphanumeric characters and spaces and converts into lowercase
#
#reversed cleaned reverses the cleaned phrase and compares it to the cleaned phrase
#
#If both are the same, it is a palindrome and returns True, else returns False'''




    cleaned = ''.join(char.lower() for char in phrase if char.isalnum()) #changes phrase to lowercase and removes spaces and non-alphanumeric characters
    reversed_cleaned = cleaned[::-1] #reverses the cleaned phrase

    return cleaned == reversed_cleaned

    #if cleaned == reversed_cleaned:
    #    print (True) # returns True if palindrome
    #else:
    #    print (False) # returns False if not palindrome
    

phrase = "A dog! A panic in a pagoda!"

expected_result = True

assert palindrome_detector(phrase) == expected_result
print("Test passed !")    
