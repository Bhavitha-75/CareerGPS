# -*- coding: utf-8 -*-
"""
Created on Thu Jul 30 17:32:12 2026

@author: Bunny

"""
from datetime import datetime
def add_skills():
    skill = input("Enter your skill:").strip()
    
    with open("skills.txt","r")as file:
        existing_skills = [line.strip().lower() for line in file]
        
    if skill.lower()in existing_skills:
        print("Skill already exists!")
    else:
      with open("skills.txt","a") as file:
        file.write(skill+"\n")
        print("Skill added sucessfully!")
        
    log_activity(f"Added Skill:{skill}")

def view_skills():
    with open("skills.txt","r") as file:
        print("\n=====My Skills=====")
        print(file.read())
        
    log_activity("Viewed Skills")
    
        
def placement_score():
    skills = int(input("Enter the number of skills you have:"))

    if skills >= 10:
        print("Placement Readiness Score:95%")
        print("Excellent! you are placement ready.")
    elif skills >= 7:
        print("Placement Readiness Score:80%")
        print("Good! Keep Improving.")
    elif skills >= 4:
        print("Placement Readiness Score:60%")
        print("Learn a few more skills.")
    else:
        print("Placement Readiness Score:40%")
        print("Start learning more skills.")
        
    log_activity("Checked Placement Score")
        
def skill_gap():
    required_skills = [
        "Git",
        "GitHub",
        "SQL",
        "Problem Solving",
        "Generative AI"
    ]
    
    with open("skills.txt","r") as file:
       my_skills = [skill.strip().lower() for skill in file.readlines()]
       
       missing = []

       for skill in required_skills:
         if skill.lower()not in my_skills:
             missing.append(skill)
       
       if len(missing) == 0:
           print("\nExcellent! You have all required skills.")
       else:
           print("\nSkills you should learn:")
           for skill in missing:
              print(".",skill)
              
    log_activity("Checked Skill Gap")
             
def weekly_progress():
    week = input("Enter Week (Example: Week 1):")
    skills = int(input("How many new skills did you learn this week?"))
    
    with open("progress.txt","a")as file:
        file.write(f" {week} - {skills} skills learned\n")
    print("Weekly progress saved successfully!")
    
    log_activity("Updated Weekly Progress")
    
def career_roadmap():
    print("\nChoose Your Career")
    print("1.AI Engineer")
    print("2.Data Scientist")
    print("3.Python Developer")
    print("4.Prompt Engineer")
    
    option = int(input("Enter your choice:"))
    
    if option == 1:
        print("\nRoadmap for AI Engineer")
        print("1.Python")
        print("2.Git&GitHub")
        print("3.SQL")
        print("4.Machine Learning")
        print("5.Deep Learning")
        print("6.Generative AI")
        print("7.Build AI Projects")
        
    elif option == 2:
        print("\nRoadmap for Data Scientist")
        print("1.Python")
        print("2.Statistics")
        print("3.SQL")
        print("4.Pandas")
        print("5.NumPy")
        print("6.Machine Learning")
        print("7.Data Visualization")
        
    elif option == 3:
        print("\nRoadmap for Python Developer")
        print("1.Python")
        print("2.OOP")
        print("3.File Handling")
        print("4.SQL")
        print("5.Git&GitHub")
        print("6.APIs")
        print("7.Django/Flask")
        
    elif option == 4:
        print("\nRoadmap for Prompt Engineer")
        print("1.Prompt Engineer")
        print("2.Generative AI")
        print("3.LLMs")
        print("4.Python Basics")
        print("5.AI APIs")
        print("6.RAG")
        print("7.AI Automation")
        
    else:
        print("Invalid Choice")
        
    log_activity(("Viewed Career Roadmap"))
        
def log_activity(activity):
    current_time = datetime.now().strftime("%d-%m-%y %H:%M:%S")
    
    with open("activity_log.txt","a") as file:
        file.write(f"{current_time}-{activity}\n")
def view_activity_log():
    print("\n===== Activity Log =====")
    
    try:
        with open("activity_log.txt","r")as file:
            print(file.read())
    except FileNotFoundError:
        print("No activity found.")
        
def search_skill():
    skill = input("Enter skill to search:").strip()
    
    with open("skills.txt","r") as file:
        skills = [line.strip() for line in file]
        
    found = False
    for s in skills:
        if s.lower() == skill.lower():
            found = True
            break
    if found:
        print("Skill found:",skill)
    else:
        print("Skill not found.")
        
    log_activity(f"Searched Skill:{skill}")
while True:
    print("="*35)
    print("    CareerGPS")
    print("A Career Readiness Tracking System")
    print("="*35)
    print("1.Add My skills")
    print("2.View My skills")
    print("3.Placement Readiness Score")
    print("4.Skill Gap Analyzer")
    print("5.Weekly Progress")
    print("6.Career Roadmap")
    print("7.View Activity Log")       
    print("8.Search Skill")
    print("9.Exit")
     
    try:
        choice = int(input("Enter your choice:"))
    except ValueError:
         print("Please enter a valid number.")
         continue

    if choice == 1:
        add_skills()
    elif choice == 2:
        view_skills()
    elif choice == 3:
        placement_score()
    elif choice == 4:
        skill_gap()
    elif choice == 5:
        weekly_progress()
    elif choice == 6:
        career_roadmap()
    elif choice == 7:
        view_activity_log()
    elif choice == 8:
        search_skill()
    elif choice == 9:
        print("Thank you for using CareerGPS!")
        break
    else:
          print("Invalid Choice")
