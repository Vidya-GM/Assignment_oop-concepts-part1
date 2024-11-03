class Author:
    def __init__(self, name: str, email: str, gender: str):
        self._name = name
        self._email = email
        self._gender = gender

    #@property  # getter for the name
    def get_name(self):
        return self._name
    
    #@property  # getter for the gender
    def get_gender(self):  # the method should be called with the same name of the attribute
        return self._gender
    
    #@property  # getter for the email
    def get_email(self):  
        return self._email
    
    def set_email(self, new_email):
        self._email = new_email
        return self._email
    def __str__(self):
        return (f"Author[name={self._name}, email={self._email}, "f"gender={self._gender}]")
    
    
    


#Author1 = Author("Aloe Vera", "isthisanemail@somewhere.com", "Male")
# #print(Author1.__str__(self))

#print(Author1.get_name())
        