from Doctor import Doctor
from Patient import Patient
import matplotlib.pyplot as plt
import seaborn as sns

class Admin:
    """A class that deals with the Admin operations"""
    
    def __init__(self, username, password, address=''):
        """
        Initializes an Admin instance.
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address. Defaults to ''.
        """
        self.__username = username
        self.__password = password
        self.__address = address

    def view(self, a_list):
        """Displays a list in an indexed format."""
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')
            
    def find_index(self, index, doctors):
        """Checks if a doctor ID exists in the list."""
        if index in range(0, len(doctors)):
            return True
        else:
            return False
        
    def find_index_of_patient(self, index, patients):
        """Checks if a doctor ID exists in the list."""
        if index in range(0, len(patients)):
            return True
        else:
            return False
    
    def get_doctor_details(self):
        """Prompts user for doctor details and returns them."""
        first_name = input('Enter the first name: ')
        surname = input('Enter the surname: ')
        speciality = input('Enter the speciality: ')
        return first_name, surname, speciality
    
    def get_patient_details(self):
        """Prompts user for doctor details and returns them."""
        first_name = input('Enter the first name: ')
        surname = input('Enter the surname: ')
        age = input('Enter the age: ')
        mobile = input('Enter the mobile: ')
        postcode = input('Enter the postcode: ')
        symptoms = input('Enter the symptoms: ')
        return first_name, surname, age, mobile, postcode, symptoms
    
    def doctor_management(self, doctors):
        """Handles registering, viewing, updating, and deleting doctors."""
        print("-----Doctor Management-----")
        print("1- Register a Dcotor")
        print("2- View Registered Doctors")
        print("3- Update Doctor Details")
        print("4- Delete a Doctor")
        op = input("Choose operation: ")
        
        if op == '1':
            first_name, surname, speciality = self.get_doctor_details()
            if any(d.get_first_name() == first_name and d.get_surname() == surname for d in doctors):
                print("Doctor already exists.")
            else:
                doctors.append(Doctor(first_name, surname, speciality))
                print("Doctor registered.")

        elif op == '2':
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full Name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    doctor_index = self.find_index(index, doctors)
                    if doctor_index:
                        break
                    else:
                        print("Doctor not found")
                except ValueError:
                    print('The ID entered is incorrect')
            
            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')
            op = int(input('Input: '))
            
            if op == 1:
                doctors[index].set_first_name(input("Enter new first name: "))
            elif op == 2:
                doctors[index].set_surname(input("Enter new surname: "))
            elif op == 3:
                doctors[index].set_speciality(input("Enter new speciality: "))
            else:
                print("Invalid option.")
                



        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

            doctor_index = int(input('Enter the ID of the doctor to be deleted: '))-1
            if  doctor_index in range(len(doctors)):
                doctors.pop(doctor_index)
                print('Doctor Deleted!')
            else:
                print('The id entered was not found')
                print('The id entered is incorrect')

       

        else:
            print('Invalid operation choosen. Check your spelling!')
    
    def patient_management(self, patients):
      
        print("-----Patient Management-----")
        print('Choose the operation:')
        print(' 1 - Register a Patient')
        print(' 2 - View Patients')
        print(' 3 - Update Patient Details')
        


        op = input("Enter your choice: ")

        

        if op == '1':
            print('Enter the patient\'s details: ')
            first_name, surname, age, mobile, postcode, symptoms = self.get_patient_details()
           
            if any(p.get_first_name() == first_name and p.get_surname() == surname and p.get_mobile() == mobile for p in patients):
                print("Patient already exists.")
                
            else:
                patients.append(Patient(first_name, surname, age, mobile, postcode, symptoms))
                print("Patient registered.")        
                Admin.save_to_file(patients)
        # View
        elif op == '2':  
            if patients:
                print("\n")
                print('ID |             Full Name          |        Doctor`s Full Name      | Age |    Mobile       | Postcode   | Symptom')
                print('-'*115)


                
                for idx, patient in enumerate(patients, start=1):
                    print(f"{idx:^3}| {patient.full_name():^30} | {patient.get_doctor():^30} | {patient.get_age():^3} | {patient.get_mobile():^15} | {patient.get_postcode():^10} | {patient.get_symptoms():^15}")
                
                
             

            else:
                print("\nNo patients available.")
       
        elif op == '3':
            while True:
                print("-----Update Patient`s Details-----")
                print('ID |             Full Name          |        Doctor`s Full Name      | Age |    Mobile       | Postcode     | Symptom')
                self.view(patients)
                try:
                    index = int(input('Enter the ID of the patient: ')) - 1
                    patient_index = self.find_index_of_patient(index, patients)
                    if patient_index:
                        break
                    else:
                        print("Patient was not found.")
                except ValueError:
                    print('The given ID is not in the list.')

            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Age')
            print(' 4 Mobile')
            print(' 5 Postcode')
            op = int(input('Input: '))

            if op == 1:
                patients[index].set_first_name(input("1. First name: "))
            elif op == 2:
                patients[index].set_surname(input("2. Surname: "))
            elif op == 3:
                patients[index].set_age(int(input("3. Age: ")))
            elif op == 4:
                patients[index].set_mobile(input("4. Mobile: "))
            elif op == 5:
                patients[index].set_postcode(input("5. Postcode: "))
            else:
                print("Invalid option.")

        else:
            print('Invalid operation chosen. Check your spelling!')

    def view_patient(self, patients):
        """Displays patient details."""
        print("-----View Patients-----")
        print('ID |           Full Name          |        Doctor`s Full Name    | Age |    Mobile     | Symptom       | Postcode')
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        """Assigns a doctor to a patient."""
        print("-----Assign-----")
        print("-----Patients-----")
        print('ID |             Full Name        |       Doctor`s Full Name     | Age |    Mobile     | Postcode      | Symptom')
        self.view(patients)
        
        patient_index = input('Please enter the patient ID: ')
        try:
            patient_index = int(patient_index) - 1
            if patient_index not in range(len(patients)):
                print('The ID entered was not found.')
                return
        except ValueError:
            print('The ID entered is incorrect')
            return
        
        print("-----Doctors Select-----")
        print('ID |          Full Name           |  Speciality')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')
        try:
            doctor_index = int(doctor_index) - 1
            if self.find_index(doctor_index, doctors):
                patients[patient_index].link(doctors[doctor_index].full_name())
                doctors[doctor_index].add_patient(patients[patient_index].full_name())
                print('The patient is now assigned to the doctor.')
            else:
                print('The ID entered was not found.')
        except ValueError:
            print('The ID entered is incorrect')
    
    def discharge(self, patients, discharge_patients):
        print("-----Discharge Patient-----")
        try:
            patient_index = int(input('Please enter the patient ID: ')) - 1  
            if 0 <= patient_index < len(patients):  
                discharge_patients.append(patients.pop(patient_index))  
                print("Patient discharged.")
            else:
                print("Invalid ID.")  
        except ValueError:
            print("Invalid input. Please enter a number.")  

    def view_discharge(self, discharged_patients):
        print("-----Discharged Patients-----")
        print('ID |           Full Name          |       Doctor`s Full Name     | Age |    Mobile     | Symptom       | Postcode')
        self.view(discharged_patients)
    
    def group_patients_by_family(self, patients):
        """Groups patients by last name and displays them."""
        if not patients:
            print("No patients to group.")
            return

        grouped_patients = {}
        for patient in patients:
            surname = patient.get_surname()
            grouped_patients.setdefault(surname, []).append(patient)

        print("\nGrouped Patients by Family:")
        print("-" * 70)
        for surname, family in grouped_patients.items():
            print(f"\nFamily: {surname}")
            print('-' * 60)
            for idx, patient in enumerate(family, start=1):
                print(f"{idx:^3}| {patient.full_name():^30} | {patient.get_doctor():^30} | {patient.get_age():^3} | {patient.get_mobile():^15} | {patient.get_postcode():^10} |{patient.get_symptoms():^15}")
        print("-" * 70)

        with open("grouped_patients.txt", "w") as f:
            f.write("Grouped Patients by Family:\n")
            f.write("-" * 70 + "\n")
            for surname, family in grouped_patients.items():
                f.write(f"\nFamily: {surname}\n")
                f.write("-" * 60 + "\n")
                for idx, patient in enumerate(family, start=1):
                    f.write(f"{idx:^3}| {patient.full_name():^30} | {patient.get_doctor():^30} | {patient.get_age():^3} | {patient.get_mobile():^15} | {patient.get_postcode():^10} |{patient.get_symptoms():^15}\n")
            f.write("-" * 70 + "\n")
        print("Patients grouped and saved to 'grouped_patients.txt'")

    def relocate_patient(self, patients, doctors):
        """Relocates a patient from one doctor to another"""
        print("\n----- Relocate Patient -----")
        if not patients:
            print("No patients available to relocate.")
            return

        print('ID |          Full Name           |      Doctor`s Full Name      ')
        print('-'*70)
        for idx, patient in enumerate(patients, start=1):
            print(f"{idx:^3}| {patient.full_name():^30} | {patient.get_doctor():^30}")

        try:
            patient_index = int(input("\nEnter the ID of the patient to relocate: ")) - 1
            if patient_index not in range(len(patients)):
                print("Invalid patient ID.")
                return
        except ValueError:
            print("Invalid input. Please enter a number.")
            return

        selected_patient = patients[patient_index]
        print("\n----- Available Doctors -----")
        print('ID |          Full Name           |  Speciality')
        print('-'*60)
        for idx, doctor in enumerate(doctors, start=1):
            print(f"{idx:^3}| {doctor.full_name():^30} | {doctor.get_speciality():^30}")

        try:
            doctor_index = int(input("\nEnter the ID of the new doctor: ")) - 1
            if doctor_index not in range(len(doctors)):
                print("Invalid doctor ID.")
                return
        except ValueError:
            print("Invalid input. Please enter a number.")
            return

        new_doctor = doctors[doctor_index]
        selected_patient.link(new_doctor.full_name())
        print(f"\n {selected_patient.full_name()} has been relocated to {new_doctor.full_name()}.")
        Admin.save_to_file(patients)    

    def update_details(self):
        print("Choose the field to be updated:")
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))
        
        if op == 1:
            self.__username = input("New username: ")
            print("Username updated. Re-login required.")
            print(f"New Username: {self.__username}")  
            self.login()  
            
        elif op == 2:
            password = input("Enter the new password: ")
            if password == input("Enter the new password again: "):
                self.__password = password
                print("Password updated. Re-login required.")
                self.login()  
                
        elif op == 3:
            self.__address = input("New address: ")
            print("Address updated.")
            
        else:
            print("Invalid option.")

    def login(self):
        print("-----Login-----")
        attempts = 3  

        while attempts > 0:
            username = input('Enter the username: ')
            password = input('Enter the password: ')

            if username == self.__username and password == self.__password:
                print("Login successful!")
                return self.__username
            else:
                attempts -= 1
                print(f"Incorrect username and password. You have {attempts} attempts left.")

        raise Exception("Too many failed login attempts. Exiting program.")

    def save_to_file(patients):
        with open("patient.txt", "w") as file:
            file.write(f'{"ID":<5}|{"Full Name":^30}|{"Doctor`s Full Name":^30}|{"Age":^5}|{"Mobile":^15}|{"Postcode":^10}|{"Symptoms":^30}\n')

            for idx, patient in enumerate(patients, start=1):
                file.write(f"{idx:<5}|{patient.full_name():^30}|{patient.get_doctor():^30}|{patient.get_age():^5}|{patient.get_mobile():^15}|{patient.get_postcode():^10}|{patient.get_symptoms():^30}\n")

    def load_patients(self):
        try:
            with open('patient.txt', 'r') as read_only:
                read_only.seek(0)
                data = read_only.readlines()
                loaded_patients = []
                if len(data) > 1: 
                    print("\nLoaded Patients:")
                    print(data[0].strip()) 
                    print("-" * 110) 
                    for line in data[1:]:  
                        parts = line.strip().split('|')
                        if len(parts) >= 7:
                            print(line.strip())  
                            first_name, surname = parts[1].strip().split()
                            doctor = parts[2].strip()
                            age = (parts[3].strip())
                            mobile = parts[4].strip()
                            postcode = parts[5].strip()
                            symptoms = parts[6].strip()
                            new_patient = Patient(first_name, surname, age, mobile, postcode, symptoms)
                            new_patient.link(doctor)
                            loaded_patients.append(new_patient)
                    print("\nPatients loaded from file and displayed above.")
                    return loaded_patients 
                else:
                    print("No data found in file. Keeping default patients.")
                    return None  
        except FileNotFoundError:
            print("No patient data file found. Keeping default patients.")
            return None

    def request_management_report(self, doctors, patients):
        print("\nManagement Report")
        print("-" * 70)
        print("Select the report you want to view:")
        print("1. Total number of doctors")
        print("2. Total number of patients per doctor")
        print("3. Total number of appointments per month per doctor")
        print("4. Total number of patients based on illness type")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        sns.set_style("darkgrid")
        plt.rcParams.update({
            'axes.facecolor': '#f4f4f4',
            'figure.facecolor': '#e0e0e0',
            'axes.edgecolor': '#333333',
            'axes.labelcolor': '#333333',
            'xtick.color': '#333333',
            'ytick.color': '#333333',
            'grid.color': '#cccccc'
        })
        
        if choice == '1':
            print(f"Total number of doctors: {len(doctors)}")
            plt.figure(figsize=(6, 4))
            plt.bar(['Total Doctors'], [len(doctors)], color='#2E86C1', edgecolor='black', alpha=0.8)
            plt.xlabel("Category", fontsize=14, labelpad=10, fontweight='bold')
            plt.ylabel("Count", fontsize=14, labelpad=10, fontweight='bold')
            plt.title("Total Number of Doctors", fontsize=16, pad=15, fontweight='bold')
            plt.yticks(range(0, len(doctors) + 1), fontsize=12)
            plt.grid(axis='y', linestyle='--', alpha=0.6)
            plt.box(False)
            plt.show()
        
        elif choice == '2':
            patients_per_doctor = {doctor.full_name(): 0 for doctor in doctors}
            
            for patient in patients:
                assigned_doctor = patient.get_doctor()
                if assigned_doctor in patients_per_doctor:
                    patients_per_doctor[assigned_doctor] += 1
            
            print("\nTotal number of patients per doctor:")
            for doctor, count in patients_per_doctor.items():
                print(f"{doctor}: {count}")
            
            plt.figure(figsize=(10, 6))
            sns.barplot(x=list(patients_per_doctor.keys()), y=list(patients_per_doctor.values()), palette='coolwarm', edgecolor='black')
            plt.xlabel("Doctors", fontsize=14, labelpad=10, fontweight='bold')
            plt.ylabel("Number of Patients", fontsize=14, labelpad=10, fontweight='bold')
            plt.title("Total Patients Per Doctor", fontsize=16, pad=15, fontweight='bold')
            plt.xticks(rotation=45, fontsize=12)
            plt.yticks(range(0, max(patients_per_doctor.values(), default=0) + 1), fontsize=12)
            plt.grid(axis='y', linestyle='--', alpha=0.6)
            plt.box(False)
            plt.show()
        
        elif choice == '3':
            appointments_per_doctor = {doctor.full_name(): 0 for doctor in doctors}
            
            for patient in patients:
                doctor = patient.get_doctor()
                if doctor in appointments_per_doctor:
                    appointments_per_doctor[doctor] += 1
            
            print("\nTotal number of appointments per doctor:")
            for doctor, count in appointments_per_doctor.items():
                print(f"{doctor}: {count}")
            
            plt.figure(figsize=(10, 6))
            sns.barplot(x=list(appointments_per_doctor.keys()), y=list(appointments_per_doctor.values()), palette='coolwarm', edgecolor='black')
            plt.xlabel("Doctors", fontsize=14, labelpad=10, fontweight='bold')
            plt.ylabel("Number of Appointments", fontsize=14, labelpad=10, fontweight='bold')
            plt.title("Appointments Per Doctor", fontsize=16, pad=15, fontweight='bold')
            plt.xticks(rotation=45, fontsize=12)
            plt.yticks(range(0, max(appointments_per_doctor.values(), default=0) + 1), fontsize=12)
            plt.grid(axis='y', linestyle='--', alpha=0.6)
            plt.box(False)
            plt.show()
        
        elif choice == '4':
            illness_counts = {}
            for patient in patients:
                illness = patient.get_symptoms()
                illness_counts[illness] = illness_counts.get(illness, 0) + 1
            
            print("\nTotal number of patients based on illness type:")
            for illness, count in illness_counts.items():
                print(f"{illness}: {count}")
            
            plt.figure(figsize=(8, 6))
            plt.pie(illness_counts.values(), labels=illness_counts.keys(), autopct='%1.1f%%',
                    colors=sns.color_palette("coolwarm"), startangle=140, wedgeprops={'edgecolor': 'black'})
            plt.title("Distribution of Patients per Illness Type", fontsize=16, pad=15, fontweight='bold')
            plt.show()
        
        else:
            print("Invalid choice! Please select a valid option.")
        
        print("-" * 70)
