from pyscript import document
clubs = {
    "Basketball Club": {
        "Description": "Play, practice, and compete in basketball while building teamwork and skills.",
        "Meeting Time": "Every Wednesday 3:00-5:00 PM",
        "Location": "Gymnasium",
        "Club Moderator": "Mr. Cacho",
        "Number of Members": 22
    },
    "Art Club": {
        "Description": "Explore creativity through painting, drawing, and sculpture.",
        "Meeting Time": "Every Monday 4:00–5:30 PM",
        "Location": "Art Studio/Gallery",
        "Club Moderator": "Mr. Alcantara",
        "Number of Members": 15
    },
    "Dance Club": {
        "Description": "Learn and perform different dance styles while promoting creativity and fitness",
        "Meeting Time": "Every Thursday 3:00–4:30 PM",
        "Location": "Rehearsal Hall",
        "Club Moderator": "Ms. Gozum | Ms. Villamayor",
        "Number of Members": 25
    },
    "Math Club": {
        "Description": "Solve puzzles, explore advanced math topics, and prepare for competitions.",
        "Meeting Time": "Every Friday 3:30–5:00 PM",
        "Location": "Room 607",
        "Club Moderator": "Ms. Casal",
        "Number of Members": 18
    }
}

def show_info(event=None):
    selected = document.querySelector("#club-select").value
    info = clubs.get(selected, {})
    lines = [f"Club Name: {selected}"]
    for key, value in info.items():
        lines.append(f"{key}: {value}")
    document.querySelector("#club-info").innerText = "\n".join(lines)