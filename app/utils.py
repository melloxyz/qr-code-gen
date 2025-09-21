from datetime import datetime

def make_vcard(name: str, phone: str = "", email: str = "", org: str = "", title: str = "") -> str:
    v = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        f"N:{name}",
        f"FN:{name}",
    ]
    if org:
        v.append(f"ORG:{org}")
    if title:
        v.append(f"TITLE:{title}")
    if phone:
        v.append(f"TEL;TYPE=CELL:{phone}")
    if email:
        v.append(f"EMAIL:{email}")
    v.append("END:VCARD")
    return "\n".join(v)

def make_ical_event(summary: str, dtstart: datetime, dtend: datetime, location: str = "", description: str = "") -> str:
    fmt = "%Y%m%dT%H%M%S"
    ics = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "BEGIN:VEVENT",
        f"SUMMARY:{summary}",
        f"DTSTART:{dtstart.strftime(fmt)}",
        f"DTEND:{dtend.strftime(fmt)}",
    ]
    if location:
        ics.append(f"LOCATION:{location}")
    if description:
        ics.append(f"DESCRIPTION:{description}")
    ics += ["END:VEVENT", "END:VCALENDAR"]
    return "\n".join(ics)
