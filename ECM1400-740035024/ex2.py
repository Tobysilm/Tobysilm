
def email_addresses(first, last, domain="@exeter.ac.uk"): #funtion which takes the first and last names lists and the domain as inputs

    emails = [] 

    for first1, last1 in zip(first, last): #iterates through both lists simultaneously
        email = f"{first1[0].lower()}.{last1.lower()}{domain}" #takes first initial and last name to create email
        emails.append(email) #adds email to list


    return emails 

first = ["Jack", "Bellatrix"]
last = ["Sparrow", "Lestrange"]

expected_result = ["j.sparrow@exeter.ac.uk", "b.lestrange@exeter.ac.uk"]

assert email_addresses(first, last) == expected_result

print("All tests passed!")