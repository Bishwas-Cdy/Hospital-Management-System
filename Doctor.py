from Person import Person

class Doctor(Person):
    """Doctor class"""

    def __init__(self, first_name, surname, speciality):  
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            speciality (string): Doctor's speciality
        """
        super().__init__(first_name, surname)  
        self.speciality = speciality
        self.patients = []
        self.__appointments = []

    def get_speciality(self):
        """Returns the speciality of the doctor"""
        return self.speciality 

    def get_appointment(self):
        """Returns the appointment of the doctor"""
        return self.__appointments 

    def set_speciality(self, new_speciality):
        """Updates the speciality of the doctor"""
        self.speciality = new_speciality  

    def add_patient(self, patient):
        """Adds a new patient to the doctor's patient list"""
        self.patients.append(patient)

    def __str__(self):
        return f'{self.full_name():^30}|{self.speciality:^15}'  
