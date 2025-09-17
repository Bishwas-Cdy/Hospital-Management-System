from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    admin = Admin('admin', '123', 'B1 1AB')  

    doctors = [
        Doctor('John', 'Smith', 'Internal Med.'),
        Doctor('Jone', 'Smith', 'Pediatrics'),
        Doctor('Jone', 'Carlos', 'Cardiology')
    ]

    patients = [
        Patient('Sara', 'Smith', 20, '07012345678', 'B1 234', 'Fever'),
        Patient('Mike', 'Jones', 37, '07555551234', 'L2 2AB', 'Cold'),
        Patient('David', 'Smith', 15, '07123456789', 'C1 ABC', 'Fever')
    ]

    

    discharged_patients = []

    
    admin.login()

    while True:
        print('-' * 40)
        print('Choose the operation:')
        print('1- Register/View/Update/Delete Doctor')
        print('2- Register/View/Update Patient')
        print('3- Group Patients by Family')
        print('4- Discharge Patients')
        print('5- View Discharged Patients')
        print('6- Assign Doctor to a Patient')
        print('7- Update Admin Details')  
        print('8- Relocate Patient to Another Doctor')
        print('9- Request Management Report')
        print('10- Save Patient\'s data to File')
        print('11- Load Patient\'s data from File')
        print('12- Quit')
        print('-' * 40)

        op = input('Select an option: ')

        if op == '1':
            admin.doctor_management(doctors)

        elif op == '2':
            admin.patient_management(patients)

        elif op == '3':
            admin.group_patients_by_family(patients)

        elif op == '4':
            admin.view_patient(patients)
            while True:
                op = input('Do you want to discharge a patient? (Y/N): ').strip().lower()
                if op in ['y', 'yes']:
                    admin.discharge(patients, discharged_patients)
                    
                    Admin.save_to_file(patients)
                elif op in ['n', 'no']:
                    break
                else:
                    print('Invalid input. Please answer with Y or N.')

        elif op == '5':
            if discharged_patients:
                admin.view_discharge(discharged_patients)
            else:
                print('No discharged patients available.')

        elif op == '6':
            admin.assign_doctor_to_patient(patients, doctors)
           
            Admin.save_to_file(patients)

        elif op == '7':
            admin.update_details()  

        elif op == '8':
            admin.relocate_patient(patients, doctors)

        elif op == '9':
            admin.request_management_report(doctors, patients)

       

        elif op == '10':
            Admin.save_to_file(patients)

        elif op == '11':  
            loaded_data = admin.load_patients()
            if loaded_data is not None: 
                patients = loaded_data


        elif op == '12':
            print('Exiting the Program. Goodbye!')
            break

        else:
            print('Invalid option. Please select a valid option.')

if __name__ == '__main__':
    main()

