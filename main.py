from pyscript import display, document

def compute_gwa():
    display("", target="student_info")
    display("", target="summary")
    display("", target="output") #wil clear past results 

   
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()  #get the values

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        filipino = float(document.getElementById("filipino").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except ValueError:
        display("⚠️ Please enter valid numeric grades for all subjects.", target="output")
        return

    weights = {
        "Science": 5,
        "Math": 5,
        "English": 5,
        "Filipino": 3,
        "ICT": 2,
        "PE": 1
    }

    #average computation
    weighted_sum = (science * 5) + (math * 5) + (english * 5) + (filipino * 3) + (ict * 2) + (pe * 1)
    total_units = sum(weights.values())
    gwa = weighted_sum / total_units

    
    display(f"Name: {first_name} {last_name}", target="student_info")

    summary = f"""
    Science: {science:.0f}
    Math: {math:.0f}
    English: {english:.0f}
    Filipino: {filipino:.0f}
    ICT: {ict:.0f}
    PE: {pe:.0f}
    """
    display(summary, target="summary")
    display(f"Your General Weighted Average (GWA) is: {gwa:.2f}", target="output")

