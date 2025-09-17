from Person import Person

class Patient(Person):
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, postcode, symptoms):
        super().__init__(first_name, surname)
        self.__age = age  
        self.__mobile = mobile
        self.__postcode = postcode
        self.__doctor = 'None'
        self.__symptoms = symptoms
        self.__appointments = []

    def get_doctor(self):
        return self.__doctor 
    
    def get_appointment(self):
        """Returns the speciality of the doctor"""
        return self.__appointments 

    def link(self, doctor):
        self.__doctor = doctor  

    def get_age(self):
        return self.__age  

    def get_mobile(self):
        return self.__mobile 

    def get_postcode(self):
        return self.__postcode  

    def get_symptoms(self):
        return self.__symptoms 
    
    def __str__(self):
        """Formatted string representation of patient"""
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__symptoms:^15}|{self.__postcode:^10}'  
    
   