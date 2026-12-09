from Traffic_Generation import *
import random
import numpy as np

quartile_length = sim_length//6
setting = ["GREEN", "RED"]

def rnd_light_sequence():
    x = random.randint(20, 90)
    array = np.ones(x, dtype=int)
    return array

def section_generator_CROSSROAD(phase, setting):
    intersection = phase_to_lane[phase][0][0]
    intersection_type = intersections[intersection]["INTERSECTION_TYPE"]
    intersection_length = len(incompatible_phases[phase])
    if intersection_length != 1:
        raise ValueError("Incorrect intersection. Must be Crossroad.")
    
    if setting == "GREEN":
        y = rnd_light_sequence()
        z = np.zeros_like(y)
    elif setting == "RED": 
        z = rnd_light_sequence()
        y = np.zeros_like(z)
    else: raise ValueError("Incompatible Setting Detected. Must be GREEN or RED")
    
    schedule = {} 
    for i in phase_to_lane[phase]:
        schedule[i] = []
        schedule[i].append(y)
      
    inc_phase = incompatible_phases[phase][0]
    for j in phase_to_lane[inc_phase]:
        schedule[j] = []
        schedule[j].append(z)
            
    return schedule


def section_generator_TJUNCTION(phase, settings):
    setting_1, setting_2 = settings
    intersection = phase_to_lane[phase][0][0]
    intersection_type = intersections[intersection]["INTERSECTION_TYPE"]
    intersection_length = len(incompatible_phases[phase])
    if intersection_length != 2:
        raise ValueError("Incorrect intersection. Must be T-Junction.")
        
    others = [p for p in intersection_groups[intersection] if p != phase]
    if len(others) != 2:
        raise ValueError("Incorrect intersection. Must be T-Junction.")
    inc_phase1, inc_phase2 = others
        
    if setting_1 not in ("GREEN", "RED") or setting_2 not in ("GREEN", "RED"):
        raise ValueError("Incompatible Settings. Settings must be GREEN or RED")
    if setting_1 == "GREEN" and setting_2 == "GREEN":
        raise ValueError("Incompatible Settings. Setting_1 and Setting_2 Must not both be Green")
    
    schedule = {}       
    
    y = rnd_light_sequence()
    z = np.zeros_like(y)    
    
    if setting_1 == "GREEN":
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(y)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(z)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(z)
        
    elif setting_2 == "GREEN":   
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(z)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(y)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(z)
            
    else:
        for i in phase_to_lane[phase]:
            schedule[i] = []
            schedule[i].append(z)
        for j in phase_to_lane[inc_phase1]:
            schedule[j] = []
            schedule[j].append(z)
        for k in phase_to_lane[inc_phase2]:
            schedule[k] = []
            schedule[k].append(y) 
    
    return schedule

def quartile_phase(phase, quartile_length):
    quartile_schedule_phase = {}
    
    
    
    return quartile_schedule
    