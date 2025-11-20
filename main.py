from pyscript import document, display

def general_weighted_average(e): #This activates the entire py script.


    First_Name = document.getElementById('First_Name').value #This is activated when you click the button
    Last_Name = document.getElementById('Last_Name').value #This is activated when you click the button
    subjects = ['Science', 'English', 'ICT', 'Math', 'Filipino', 'PE'] #This shows the list of subjects
    Science = float(document.getElementById('Science').value) #This is to show the value of the subject
    English = float(document.getElementById('English').value) #This is to show the value of the subject
    ICT = float(document.getElementById('ICT').value) #This is to show the value of the subject
    Math = float(document.getElementById('Math').value) #This is to show the value of the subject
    Filipino = float(document.getElementById('Filipino').value) #This is to show the value of the subject
    PE = float(document.getElementById('PE').value) #This is to show the value of the subject
    weighted_sum = (Science * 5 + English * 5 + ICT * 2 + Math * 5 + Filipino * 2 + PE * 1) #This equates the numbers
    total_units = (5 * 3) + 3 + 2 + 1 #This shows the value of each subject so it could be calculated
    gwa =  weighted_sum / total_units #This summarizes the entire script above
    summary = f""" {subjects[0]}: {Science: .0f} 
    {subjects[1]}: {English: .0f} 
    {subjects[2]}: {ICT: .0f} 
    {subjects[3]}: {Math: .0f} 
    {subjects[4]}: {Filipino: .0f} 
    {subjects[5]}: {PE: .0f} 
        """
    display(f'Name: {First_Name} {Last_Name}', target="student_info") #
    display(summary, target='summary') #This shows the list of the grades
    display(f'Your general weighted average is {gwa:.2f})', target='output',) #This shows the entire summary of the grades




