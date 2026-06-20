import pandas as pd
import os
import shutil

# Create photos folder if it doesn't exist
if not os.path.exists('photos'):
    os.makedirs('photos')
    print("✅ Photos folder created")

# Synthetic demo database - completely fake children
demo_cases = [
    {
        'case_id': 'PMCF-2025-001',
        'name': 'Ali Hassan',
        'age': 8,
        'gender': 'Male',
        'province': 'Sindh',
        'district': 'Dadu',
        'city': 'Johi',
        'last_seen_date': '2025-03-15',
        'last_seen_location': 'Near Government School, Johi',
        'father_name': 'Hassan Ahmed',
        'contact_number': '0300-1234567',
        'status': 'Searching',
        'reported_to': 'Roshni Helpline',
        'description': 'Dark complexion, black hair, wearing blue shirt',
        'photo_path': 'photos/case_001.jpg'
    },
    {
        'case_id': 'PMCF-2025-002',
        'name': 'Sara Bibi',
        'age': 6,
        'gender': 'Female',
        'province': 'Punjab',
        'district': 'Lahore',
        'city': 'Lahore City',
        'last_seen_date': '2025-04-02',
        'last_seen_location': 'Anarkali Bazaar, Lahore',
        'father_name': 'Muhammad Akram',
        'contact_number': '0321-9876543',
        'status': 'Searching',
        'reported_to': 'ZARRA Alert',
        'description': 'Fair complexion, brown hair, wearing pink dress',
        'photo_path': 'photos/case_002.jpg'
    },
    {
        'case_id': 'PMCF-2025-003',
        'name': 'Ahmed Khan',
        'age': 10,
        'gender': 'Male',
        'province': 'KPK',
        'district': 'Swat',
        'city': 'Mingora',
        'last_seen_date': '2025-02-20',
        'last_seen_location': 'Main Bazaar, Mingora',
        'father_name': 'Khan Muhammad',
        'contact_number': '0333-5556789',
        'status': 'Found',
        'reported_to': 'Zainab Alert',
        'description': 'Medium complexion, black hair, wearing grey shalwar kameez',
        'photo_path': 'photos/case_003.jpg'
    },
    {
        'case_id': 'PMCF-2025-004',
        'name': 'Fatima Noor',
        'age': 7,
        'gender': 'Female',
        'province': 'Balochistan',
        'district': 'Quetta',
        'city': 'Quetta City',
        'last_seen_date': '2025-05-10',
        'last_seen_location': 'Liaquat Bazaar, Quetta',
        'father_name': 'Noor Ahmed',
        'contact_number': '0344-1112233',
        'status': 'Searching',
        'reported_to': 'CPLC',
        'description': 'Fair complexion, long black hair, wearing white frock',
        'photo_path': 'photos/case_004.jpg'
    },
    {
        'case_id': 'PMCF-2025-005',
        'name': 'Usman Ali',
        'age': 9,
        'gender': 'Male',
        'province': 'Sindh',
        'district': 'Karachi',
        'city': 'Karachi City',
        'last_seen_date': '2025-04-28',
        'last_seen_location': 'Saddar Area, Karachi',
        'father_name': 'Ali Muhammad',
        'contact_number': '0312-7778899',
        'status': 'Searching',
        'reported_to': 'Roshni Helpline',
        'description': 'Dark complexion, short black hair, wearing red t-shirt',
        'photo_path': 'photos/case_005.jpg'
    },
    {
        'case_id': 'PMCF-2025-006',
        'name': 'Zainab Hussain',
        'age': 5,
        'gender': 'Female',
        'province': 'Punjab',
        'district': 'Faisalabad',
        'city': 'Faisalabad City',
        'last_seen_date': '2025-06-01',
        'last_seen_location': 'Clock Tower Chowk, Faisalabad',
        'father_name': 'Hussain Nawaz',
        'contact_number': '0301-4445566',
        'status': 'Searching',
        'reported_to': 'ZARRA Alert',
        'description': 'Fair complexion, curly hair, wearing yellow dress',
        'photo_path': 'photos/case_006.jpg'
    },
    {
        'case_id': 'PMCF-2025-007',
        'name': 'Hassan Raza',
        'age': 11,
        'gender': 'Male',
        'province': 'Sindh',
        'district': 'Sukkur',
        'city': 'Sukkur City',
        'last_seen_date': '2025-03-30',
        'last_seen_location': 'Sukkur Barrage Area',
        'father_name': 'Raza Ali',
        'contact_number': '0315-2223344',
        'status': 'Searching',
        'reported_to': 'Roshni Helpline',
        'description': 'Medium complexion, black hair, wearing green shirt',
        'photo_path': 'photos/case_007.jpg'
    },
    {
        'case_id': 'PMCF-2025-008',
        'name': 'Aisha Malik',
        'age': 8,
        'gender': 'Female',
        'province': 'KPK',
        'district': 'Peshawar',
        'city': 'Peshawar City',
        'last_seen_date': '2025-05-22',
        'last_seen_location': 'Qissa Khwani Bazaar, Peshawar',
        'father_name': 'Malik Zafar',
        'contact_number': '0346-8889900',
        'status': 'Searching',
        'reported_to': 'Zainab Alert',
        'description': 'Fair complexion, brown eyes, wearing blue frock',
        'photo_path': 'photos/case_008.jpg'
    },
]

# Save to CSV
df = pd.DataFrame(demo_cases)
df.to_csv('missing_children_db.csv', index=False)

print("✅ Demo database created successfully!")
print(f"Total cases: {len(df)}")
print(f"Searching: {len(df[df['status']=='Searching'])}")
print(f"Found: {len(df[df['status']=='Found'])}")
print(f"\nProvinces covered: {df['province'].unique().tolist()}")
print(f"\nSample case:")
print(df.iloc[0][['case_id','name','age','province','status']])