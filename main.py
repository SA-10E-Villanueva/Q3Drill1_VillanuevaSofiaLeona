from pyscript import document

def feed_mee(event):
    #I changed it from calculating a students' grade to checking the inputted amount of apples
    applez = int(document.getElementById("applez").value)

    #The amount of apples they can enter...
    if 1 <= applez <= 5:
        result = "I'M STARVING. FEED ME MORE MORE!!!"
    elif 6 <= applez <= 10:
        result = "OK whatever I get it apples are expensive but it's STILL NOT ENOUGH!"
    elif 11 <= applez <= 20:
        result = "Listen closely. Do you hear that. That's crunching. The crunching of apples. I'm so joyful."
    elif 21 <= applez <= 30:
        result = "TOO MUCH APPLES TOO MUCH APPLES NO MORE PLEASE THANKS"
    else:
        result = "I want... Only 1 apple...Or 30 apples... Or anything in between that... Try again..."

    document.getElementById("result").innerText = result

