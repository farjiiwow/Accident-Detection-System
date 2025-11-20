from alert_system import get_laptop_location, send_accident_alert


lat, lon = get_laptop_location()
print(f"Location: {lat}, {lon}")


if lat and lon:
    send_accident_alert(99.5, lat, lon)
else:
    print("Using dummy coordinates for test")
    send_accident_alert(99.5, 28.7041, 77.1025)  
