from pyscript import display, document

def calculate_gwa(event):
    # Get input values
    first_name = document.getElementById('Name').value
    last_name = document.getElementById('LastName').value

    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    # Subject list with grades
    subjects = {
        "Science": science,
        "Math": math,
        "English": english,
        "Filipino": filipino,
        "ICT": ict,
        "PE": pe
    }

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1  # 21 total units
    gwa = weighted_sum / total_units

    summary = f"<strong>Name:</strong> {first_name} {last_name}<br><br><strong>Subject Grades:</strong><br>"
    for subject, grade in subjects.items():
        summary += f"{subject}: {grade:.0f}<br>"

    document.getElementById('result').innerHTML = summary
    document.getElementById('gwa').innerHTML = f'<strong>Your General Weighted Average is: {gwa:.2f}</strong>'


clubs = {
    "marching_band": {
        "name": "Marching Band",
        "description": "A musical ensemble that combines instrumental music with coordinated movement and formations.",
        "meeting_time": "Tuesday and Wednesday 03:00-4:30 PM",
        "location": "Band Room",
        "moderator": "Mr. Emilio Alumno",
        "members": 45
    },
    "glee_club": {
        "name": "Glee Club",
        "description": "A vocal ensemble focused on choral singing and musical performances.",
        "meeting_time": "Monday 03:00-05:00 PM",
        "location": "High School Music Room",
        "moderator": "Mr. Denver Martin",
        "members": 30
    },
    "dance_club": {
        "name": "Dance Club",
        "description": "A club dedicated to various dance styles and choreography performances.",
        "meeting_time": "Tuesday 03:00-05:00 PM",
        "location": "Teatro Preciosa",
        "moderator": "Mr. Alfred Cases",
        "members": 25
    },
    "math_club": {
        "name": "Math Club",
        "description": "A club for students passionate about mathematics and problem-solving.",
        "meeting_time": "Monday 02:30-03:00 PM",
        "location": "Room 404",
        "moderator": "Mr. Nicole Gabuya",
        "members": 20
    },
    "science_club": {
        "name": "Science Club",
        "description": "A club focused on scientific exploration, experiments, and research projects.",
        "meeting_time": "Tuesday 03:00-04:00 PM",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 35
    },
    "communications_arts": {
        "name": "Communications Arts Club",
        "description": "A club dedicated to developing communication skills, writing, and media arts.",
        "meeting_time": "Wednesday 03:00-04:00 PM, Friday 03:00-04:00 PM",
        "location": "Room 406",
        "moderator": "Ms. Yannis Fernandez",
        "members": 28
    },
    "cocc": {
        "name": "COCC (Cadet Officer Candidate Course)",
        "description": "A military training program that develops leadership and discipline among students.",
        "meeting_time": "Wednesday 02:30-04:30 PM",
        "location": "Quadrangle/Teatro Preciosa",
        "moderator": "SSgt. Jemima David PA (Res)",
        "members": 40
    },
    "social_science": {
        "name": "Social Science Club",
        "description": "A club focused on understanding society, culture, and human behavior.",
        "meeting_time": "Tuesday 03:00-4:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 22
    },
    "volleyball_varsity": {
        "name": "Volleyball Varsity",
        "description": "The school's competitive volleyball team representing the institution in tournaments.",
        "meeting_time": "Wednesday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 15
    },
    "basketball_varsity": {
        "name": "Basketball Varsity",
        "description": "The school's competitive basketball team representing the institution in tournaments.",
        "meeting_time": "Monday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 12
    }
}

def display_club_info(event):
    selected_club = document.getElementById('clubSelect').value
    
    if selected_club == "":
        document.getElementById('clubDisplay').style.display = 'none'
        return
    
    club = clubs[selected_club]
    
    club_info = f"""
    <div class="club-info">
        <h3>{club['name']}</h3>
        <p><strong>Description:</strong> {club['description']}</p>
        <p><strong>Meeting Time:</strong> {club['meeting_time']}</p>
        <p><strong>Location:</strong> {club['location']}</p>
        <p><strong>Club Moderator:</strong> {club['moderator']}</p>
        <p><strong>Number of Members:</strong> {club['members']} students</p>
    </div>
    """
    
    document.getElementById('clubDisplay').innerHTML = club_info
    document.getElementById('clubDisplay').style.display = 'block'